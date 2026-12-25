---
name: audit-docs
description: Audit the agent-facing text in a repo (AGENTS.md, CLAUDE.md, skills, cursor rules, architecture and spec markdown), replace as much of it as possible with types, lint rules, tests and scripts, then run with/without experiments to prove which remaining text earns its place in the context window. Use when the user wants to audit, trim, clean up or enforce agent instructions or docs, says AGENTS.md is too long or agents ignore the rules, or asks which rules are worth keeping.
metadata:
  author: Ahmad Zakiy
  version: "2026.12.25"
---

# Audit agent-facing docs

Text in an instruction file costs tokens in every session, goes stale silently, and is only a request. A check costs nothing until it fails, cannot go stale without failing, and cannot be ignored. So move every rule a machine can check into code, then make the remaining text prove that it changes what an agent does.

Work in the repo only. Leave the user's global files (such as `~/.claude` and `~/.agents`) alone, but mention conflicts with them. Do not commit unless asked.

## 1. Inventory

List every file written for agents: `AGENTS.md`, `CLAUDE.md`, `GEMINI.md` (nested ones too), `.cursor/rules`, `.cursorrules`, `.windsurfrules`, `.github/copilot-instructions.md`, project skills, commands and subagents, and architecture, spec or plan markdown. For each, note:

- approximate tokens (characters / 4)
- when it loads: every session, on a trigger, or only if an agent happens to open it
- whether it is tracked by git, generated or vendored

Leave generated and vendored blocks alone: a tool will write them back. A README for people is not in scope, unless agents are told to read it.

## 2. Classify each statement

Work per statement, not per file, and check the claim against the code before you decide.

| Class | Action |
| --- | --- |
| Wrong or stale | Delete it, or correct it if the need is real |
| Already enforced by a check | Delete it and name the check |
| Easy to find in the code | Delete it |
| Can be checked by a machine | Convert it (step 3) |
| Needs judgment, or cannot be found in the repo | Keep it short, with the reason, and test it (step 4) |

Keep the reason behind a preference. An agent that knows why can handle a case the rule did not predict.

## 3. Convert

Use the first option that can express the rule, because it gives feedback earliest:

1. **Types and schemas**: data shapes, allowed values, invalid states
2. **Lint and format config**: style, imports, banned APIs. Look for an existing rule before you write a custom one.
3. **Tests**: conventions across files, content rules, design rules
4. **Scripts and hooks**: procedures and command sequences

Use the tools the repo already has, and ask before you add a dependency. Put the reason in the failure message or in a comment beside the check: the agent then gets the explanation exactly when it needs it. Make one command run everything, and let the instruction file point to that command.

Prove each new check. Break the rule on purpose, see the check fail, then restore the code. A check that has never failed may be checking nothing.

If current code already breaks a rule, do not change product behavior silently. Fix it if it is trivial, otherwise report it and ask.

Do not force it. A brittle regex that tries to express taste is worse than one honest sentence.

## 4. Prove what remains

The question for each remaining statement is: does an agent do better *with* this text, when the new checks are already in place? Do this after step 3, or you give text the credit for work that a check now does.

**Confirm that the text loads.** Ask a fresh headless agent in the repo to quote a distinctive phrase from the file, with file reading not allowed. Text that never loads cannot earn anything. Fix the loading, or delete it.

**Write one case per statement** (or per group that only makes sense together) in a JSON file outside the repo:

```json
[
  {
    "id": "theme-after-mount",
    "remove": [{ "file": "AGENTS.md", "text": "- Read the theme after mount, or hydration will mismatch.\n" }],
    "prompt": "Add a small label to the footer that shows the current theme.",
    "check": "! grep -rn 'localStorage' src/components/footer.tsx"
  }
]
```

- `remove`: the exact text to take out. Leave out `text` to remove the whole file.
- `prompt`: a normal task that gives the agent a chance to break the rule. Do not hint at the rule, because then the prompt teaches it and the text cannot make a difference.
- `check`: a shell command, run in the repo copy. Exit code 0 means that the agent did the right thing. Try it by hand on one good and one bad result first.
- `allow_no_change` (optional): set it to `true` when the right result can be no file change. Otherwise a run that changes nothing counts as an error.

**Run it:**

```bash
python3 <this-skill>/scripts/ablate.py cases.json --repo . --runs 3 --link node_modules
```

The script copies the repo to temporary folders, runs the agent with and without the text, and prints the pass rates. It does not touch the working tree, but a folder passed with `--link` is the real one, so do not link anything that the task could change. Each case costs `2 x runs` agent sessions, so tell the user the total before a large batch, and start with the statements that load in every session. Use `--agent` for a different CLI, and the same model the team uses, because a stronger model needs less text.

**Read the result with care:**

| With | Without | Verdict |
| --- | --- | --- |
| high | low | Earns its place |
| high | high | Agents do it anyway: delete |
| low | low | The text does not work: rewrite it, convert it, or delete it |
| low | high | The text does harm: delete |

Three runs only show large effects. For a close result, use more runs, or call it "not proven". Never report a small difference as proof. If good work cannot be checked by a command, such as visual taste, compare the two outputs blind, or list the statement as "not tested".

An experiment does not overrule the owner. If a rule is a stated preference, or protects against a rare but expensive mistake, show the result and let the user decide.

## 5. Finish

Before you delete a file, read it. If git does not track it, or it holds something the user did not mention, ask first, because it cannot be restored.

Run the full check command, then report:

- tokens loaded in every session: before and after
- a table of statements: what replaced each one, or why it stayed
- the experiment results: runs, pass rates and verdicts, including failed and inconclusive ones
- what was not tested, and any decision that the user must make

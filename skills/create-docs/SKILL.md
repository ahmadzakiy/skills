---
name: create-docs
description: Create or refresh the four project docs that tell agents and teammates how this product is built - AGENTS.md, docs/PRODUCT.md (product principles), docs/DESIGN.md (design principles) and docs/SECURITY.md (threat model). Files that already exist are audited against the code and replaced. Use when the user wants to create, set up, regenerate or update any of these files, or to write down product principles, design principles or a threat model. To turn existing rules into lint rules and tests, or to measure which rules work, use audit-docs instead.
metadata:
  author: Ahmad Zakiy
  version: "2026.12.31"
---

# Create project docs

Leave the project with four short files that make an agent build things the team's way, not the way it assumes a product should work:

| File | Answers |
| --- | --- |
| `AGENTS.md` | How do I work in this repo, and which doc do I read when? |
| `docs/PRODUCT.md` | Who is this for, and what do we choose when two good options conflict? |
| `docs/DESIGN.md` | How should it look, read and behave, and why? |
| `docs/SECURITY.md` | What do we protect, from whom, and which risks do we accept? |

If the user names only some of them, do only those. Do not commit unless asked.

## Find out what is true

Read the code, config, README, existing docs and git history first. Then ask the user about what the repo cannot tell you, in one batch of at most five questions, the ones that change the files most, each with your best guess as the proposed answer. Code shows what the team did, not what they meant, so the questions worth asking are usually: who the product is for, what it refuses to do, which trade-off wins, and which security risks are acceptable.

Never present a guess as the team's principle, convention or accepted risk. Those need a source: a person, a doc or a commit message. That the code does something, or that nobody objected, is not a decision. If you get no answer, or did not ask, still write the file, but put the guess only under a last heading, `## Unconfirmed`, with the evidence for it. An agent will obey whatever these files say, so an invented rule does more damage than a missing one.

## If a file already exists

Audit it, then replace it with the better version:

- Check each statement against the code. Keep what is true and useful, correct what is stale, and drop what any agent can see in the code.
- Keep decisions and reasons that people wrote, even if you cannot find proof for them in the code. If the code contradicts one, ask which is right: the code may be the bug.
- Look for the same content under other names, such as `CLAUDE.md`, `.cursor/rules` or `docs/architecture.md`. Point to it or merge it, so that each fact has one home. Ask before you delete another file.
- If the file has changes that git does not have, ask before you replace it, because the old text cannot be restored.

## What belongs in each file

A principle earns its place when it settles a choice between two reasonable options. "Keep it simple" settles nothing. "Prefer one good default over a setting, because our users never open settings" does. Give the reason with each one, so that a reader can handle a case it did not predict.

**`AGENTS.md`** loads in every session, so every line costs. One or two sentences on what the project is, the commands to install, run, test and check, the conventions and traps that the code does not show, and one line per doc that says when to read it ("Read `docs/SECURITY.md` before you change auth, input handling or data access"). Run the commands that are safe to run before you write them down. Aim for less than 60 lines.

**`docs/PRODUCT.md`**: the users and the job they need done, the product principles in order of priority, and what the product deliberately does not do.

**`docs/DESIGN.md`**: the design principles, the patterns to reuse and the ones to avoid, the tone of the text, and the accessibility bar. Point to the tokens and components instead of copying their values, because copies go stale. If there is no visual interface, cover the one that people do use: commands, API, output, error messages.

**`docs/SECURITY.md`** is a threat model for this product, not a checklist. Without one, agents assume the worst and add protection that nobody needs. Cover:

- what is worth protecting, and where it lives
- who can reach what, and where trusted meets untrusted
- the threats we care about, and what the code does about each
- the risks that someone decided to accept, with the reason, so that nobody "fixes" them
- what an agent must ask about before it changes

Say what the code does now, not what it should do. If you find a real vulnerability, or a secret in the repo, tell the user in the chat and leave it out of the file, because the file may be public.

GitHub shows `docs/SECURITY.md` as the security policy of a repo that has none in `.github/` or the root. If that applies, add a line on how to report a vulnerability, and ask the user for the contact. If a policy already exists in one of those places, leave it alone and link to it.

## Before you finish

- Each doc fits on about one page, is specific to this project, and uses the language of the existing docs.
- Every path, command and link in the files exists.
- `AGENTS.md` really loads in the tools the team uses. Claude Code 2.1.277 and later reads it directly, but by default not when the project also has a `CLAUDE.md`. If there is one, offer to make it import the file with a line `@AGENTS.md`, and to remove the rules it repeats. Do not add a `CLAUDE.md` for this if there is none.

Then report which files you created or replaced, what you removed from the old versions and why, and what is still unconfirmed.

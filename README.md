# Zakiy's Skills

[Agent Skills](https://agentskills.io/home) I use with coding agents such as Claude Code, Codex and Cursor.

## Installation

Install one skill:

```bash
npx skills add ahmadzakiy/skills --skill summarize
```

Choose from the full list:

```bash
npx skills add ahmadzakiy/skills
```

Add `-g` to install for all your projects instead of the current one. For more options, see the [skills CLI](https://github.com/vercel-labs/skills).

## Skills

| Skill | What it does |
| --- | --- |
| [summarize](skills/summarize) | Summarizes the current chat session in ASD-STE100 Simplified Technical English |
| [create-docs](skills/create-docs) | Creates or refreshes `AGENTS.md`, `docs/PRODUCT.md`, `docs/DESIGN.md` and `docs/SECURITY.md` for a project |
| [audit-docs](skills/audit-docs) | Turns agent instructions into types, lint rules and tests, then measures which remaining text is worth keeping |

`audit-docs` includes a script that needs Python 3 and git, and runs the `claude` CLI by default.

## Repository layout

- `skills/`: the skills published from this repo.
- `.agents/skills/`: third-party skills used while working on this repo. `skills-lock.json` records their sources.

See [docs/skill-versioning.md](docs/skill-versioning.md) for how releases are versioned.

## License

MIT

# Skill versioning

## Releases

Each skill lives in `skills/<name>/` and has a calendar version, `YYYY.M.D`, in its `SKILL.md`:

```yaml
metadata:
  version: "2026.12.25"
```

When you change a skill:

1. Update `metadata.version`.
2. Update the table in `README.md` if the purpose of the skill changed.
3. Run `npx skills add . --list` from the repo root to check that the skill is still found.

Git history keeps the older versions. If someone needs a version that never changes, copy the skill to a dated folder such as `skills/<name>-2026-12-25/`, and use the same value for `name` in its `SKILL.md`. Names can hold only lowercase letters, numbers and hyphens, so do not use dots. The website does not list dated folders.

## Lockfile

`skills-lock.json` belongs to the `skills` CLI. It records the source and content hash of the third-party skills in `.agents/skills/`. It does not cover the skills in `skills/`, so a release does not change it.

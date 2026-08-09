Prompts: 

make cursor skill called "/latex-fix" that does @4-no_latex.md

/latex-fix @app2.py only

## Where to put a skill

Create a folder named after the skill with a `SKILL.md` inside. Pick one location:

| Type | Path | Scope |
|------|------|-------|
| Project | `.cursor/skills/latex-fix/SKILL.md` | This repo only; share via git |
| Personal | `~/.cursor/skills/latex-fix/SKILL.md` | All projects on your machine |

- **Project:** from the repo root, create `.cursor/skills/latex-fix/SKILL.md` and commit it.
- **Personal:** create `~/.cursor/skills/latex-fix/SKILL.md` (`~` = your user home, e.g. `%USERPROFILE%` on Windows). Do not commit personal skills into the repo.

Do not put skills in `~/.cursor/skills-cursor/` — that folder is reserved for Cursor built-ins.

This demo uses the **project** path: `.cursor/skills/latex-fix/SKILL.md`

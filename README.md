# Cursor + Streamlit — Demo Script

Talk/demo outline for the topics in [`notes/`](notes/). From lightning talk at PyCon Indonesia 2026

---

## 0. AGENTS.md for Streamlit repos

**Note:** [`notes/0-agents.md`](notes/0-agents.md) · **File:** [`AGENTS.md`](AGENTS.md)

**Say / show**

- Cursor Agents read `AGENTS.md` as persistent project rules.
- For Streamlit repos, put the constraints the agent always forgets: don’t `streamlit run` (app is already running), prefer defs, no `st.experimental_*`, chat input at the bottom, no dividers, no versions in `requirements.txt`, LaTeX display rules, Neon org ownership, etc.
- Demo: `@AGENTS.md` in chat so the agent loads those rules before coding.

**Talking point:** Rules beat repeating yourself every prompt.

---

## 1. Context7 — current library docs in Cursor

**Note:** [`notes/1-Context7.md`](notes/1-Context7.md)

**Say / show**

- Models guess APIs from training data; Streamlit moves fast.
- Context7 is an MCP server that pulls up-to-date library docs into the agent.

**Setup (live or pre-done)**

```bash
npx ctx7 setup --cursor
```

- OAuth → API key → Cursor config. Restart Cursor when it finishes.
- Demo: ask for a recent Streamlit API and show the agent using Context7 instead of inventing old APIs.

---

## 2. @Docs — Streamlit documentation in chat

**Note:** [`notes/2-docs.md`](notes/2-docs.md)  
**Docs:** https://docs.streamlit.io/develop/api-reference

**Say / show** — sample prompts:

```text
@Docs Streamlit show me how to build a multipage app with st.navigation

@Docs Streamlit what's the difference between st.cache_data and st.cache_resource?

@Docs Streamlit how do fragments work?
```

**When `@Docs` isn’t enough:** force a specific page into the prompt:

```text
see https://docs.streamlit.io/develop/api-reference/data/st.metric and add
a delta indicator that shows +12% vs last week with help="Compared to last week"
```

**Pair `@Docs` with `@AGENTS.md`:**

```text
@AGENTS.md @Docs Streamlit add a chat page with st.navigation and st.chat_input.
Keep chat input at the bottom
```

**Talking point:** Docs for the API, `AGENTS.md` for project constraints — use both in one prompt. Sometimes you still paste the exact doc URL.

---

## 3. Keyboard shortcut — run Streamlit fast

**Note:** [`notes/3-keyboard_shotcuts.md`](notes/3-keyboard_shotcuts.md)

**Say / show**

- Custom binding: `Alt+Shift+S` → new terminal → `streamlit run app.py`.
- File: `%APPDATA%\Cursor\User\keybindings.json`
- Command Palette → **Preferences: Open Keyboard Shortcuts (JSON)** → add:

```json
{
    "key": "alt+shift+s",
    "command": "runCommands",
    "args": {
        "commands": [
            "workbench.action.terminal.new",
            {
                "command": "workbench.action.terminal.sendSequence",
                "args": {
                    "text": "streamlit run app.py\r"
                },
                "delay": 500
            }
        ]
    }
}
```

**Callouts:** `\r` = Enter; `delay: 500` waits for the terminal; change `"text"` for `app2.py`, etc.

**Reminder for agents:** once the app is running, don’t bash `streamlit run` again — the app reruns on save.

---

## 4. No accidental LaTeX in Streamlit

**Note:** [`notes/4-no_latex.md`](notes/4-no_latex.md)

**Problem:** Streamlit treats `$...$` as math. Prices like `$3.50` break the UI.

**Fix (display only):**

```python
def replace_dollar_with_fullwidth(text):
    if not isinstance(text, str):
        return text
    return text.replace("$", "＄")
```

```python
st.markdown(replace_dollar_with_fullwidth(message))
```

**Rules to stress**

- Apply only at render time (`st.markdown`, streaming UI).
- Do **not** transform stored chat history, downloads, or exports.
- `$` (U+0024) → `＄` (U+FF04 fullwidth) — looks the same, not a LaTeX delimiter.

**Demo:** show broken markdown with `$`, then the fixed display path (e.g. contrast `app.py` / `app2.py` / `app_fixed.py` as you prefer).

---

## 5. Turn the fix into a Cursor Skill — `/latex-fix`

**Note:** [`notes/5-make_skill.md`](notes/5-make_skill.md) · **Skill:** [`.cursor/skills/latex-fix/SKILL.md`](.cursor/skills/latex-fix/SKILL.md)

**Say / show**

- Skills package a repeatable workflow the agent can run on demand.
- Create the skill once from your notes:

```text
make cursor skill called "/latex-fix" that does @4-no_latex.md
```

- **Where to put a skill** — folder named after the skill with a `SKILL.md` inside:

| Type | Path | Scope |
|------|------|-------|
| Project | `.cursor/skills/latex-fix/SKILL.md` | This repo only; share via git |
| Personal | `~/.cursor/skills/latex-fix/SKILL.md` | All projects on your machine |

- **Project:** from the repo root, create `.cursor/skills/latex-fix/SKILL.md` and commit it.
- **Personal:** create `~/.cursor/skills/latex-fix/SKILL.md` (`~` = user home, e.g. `%USERPROFILE%` on Windows). Do not commit personal skills into the repo.
- Do **not** put skills in `~/.cursor/skills-cursor/` — that folder is reserved for Cursor built-ins.
- This demo uses the **project** path: [`.cursor/skills/latex-fix/SKILL.md`](.cursor/skills/latex-fix/SKILL.md)

**Demo prompt** (run the skill on one file):

```text
/latex-fix @app2.py only
```

- Walk the skill checklist: find display paths → add helper if missing → wrap UI only → leave storage/exports alone.

**Talking point:** Notes become skills; skills become muscle memory for the whole team.

---

## 6. Prompt library

**Note:** [`notes/6-prompts.md`](notes/6-prompts.md)

**Point people to:** https://github.com/truevis/cursor_prompts

Reusable Cursor prompts for day-to-day Streamlit / agent work — contibute!

---

## 7. `.gitignore` — ship it, especially for secrets

**Note:** [`notes/7-gitignore.md`](notes/7-gitignore.md) · **File:** [`.gitignore`](.gitignore)

**Say / show**

- Do **not** ignore `.gitignore` itself — commit it so the whole team (and agents) share the same ignore rules.
- Must-ignore for Streamlit: `.streamlit/secrets.toml` (API keys, Neon, etc.).
- Open [`.gitignore`](.gitignore) and point at the secrets line first.

**Talking point:** Secrets stay local; `.gitignore` stays in the repo.

---

## Repo map

| Path | Role |
|------|------|
| [`AGENTS.md`](AGENTS.md) | Project rules for Cursor Agent |
| [`notes/`](notes/) | Source notes for this script |
| [`app.py`](app.py), [`app2.py`](app2.py), [`app_fixed.py`](app_fixed.py) | Streamlit demo apps |
| [`.cursor/skills/latex-fix/`](.cursor/skills/latex-fix/) | `/latex-fix` skill |
| [`.gitignore`](.gitignore) | Ignore secrets (e.g. `.streamlit/secrets.toml`) — commit this file |
| [`requirements.txt`](requirements.txt) | Dependencies (no pinned versions) |

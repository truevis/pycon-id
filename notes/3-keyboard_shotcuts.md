# Cursor keyboard shortcut: run Streamlit

Custom shortcut that opens a new terminal and runs `streamlit run app.py`.

**Key:** `Alt+Shift+S`  
**File:** `%APPDATA%\Cursor\User\keybindings.json`

## Procedure

1. Open the Command Palette: `Ctrl+Shift+P`
2. Run **Preferences: Open Keyboard Shortcuts (JSON)**
3. Add a binding that uses `runCommands` to chain steps:
   - open a new terminal
   - wait briefly (`delay`)
   - send `streamlit run app.py` plus Enter (`\r`)
4. Save the file — the shortcut applies immediately

## Binding to add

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

## Notes

- `runCommands` runs several actions from one shortcut.
- `\r` is Enter, so the command runs right after it is typed.
- `delay: 500` gives the new terminal time to start before sending text.
- To use a different key, change `"key"` (for example `"ctrl+alt+s"`).
- To run a different app, change the path in `"text"` (for example `"streamlit run app2.py\r"`).

## Optional: Keyboard Shortcuts UI

For a single command (not a multi-step sequence):

1. Open Keyboard Shortcuts: `Ctrl+K` then `Ctrl+S`, or Command Palette → **Keyboard Shortcuts**
2. Search for the command
3. Click the pencil, press the desired keys, press Enter

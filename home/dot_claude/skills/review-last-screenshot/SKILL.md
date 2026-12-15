---
name: review-last-screenshot
description: Look at the most recent screenshot(s) in a folder and review them for the step the user is working on. Use whenever the user says "look at my last screenshot", "check the screenshot", "see the screenshot for this step", "review the image I just took", or refers to a screenshot without attaching it.
---

# Review the last screenshot

The screenshot folder is a parameter: use the folder the user gives, else the default `E:\Pictures\Screenshots` (French Windows names: `Capture d'écran YYYY-MM-DD HHMMSS.png`). Ask the user if the folder doesn't exist.

## Steps

1. Get the files with the script, never with `ls`: `python ~/.claude/skills/review-last-screenshot/scripts/latest.py [N] [FOLDER]`. It prints the N newest absolute paths (default 1), newest first, sorted by file name so the result is deterministic. Use the number the user gave for N (pass 1 if they gave none but gave a folder) and the folder they gave for FOLDER (omit it for the default). It exits with an error if the folder doesn't exist.
2. Read each path with the Read tool (it displays images). Do NOT run OCR by default: reading the image directly keeps layout and UI state (selected radio, disabled button, toggle off, checked box), which OCR loses, and OCR garbles text (eval 2026-12-15: 67% exact-phrase recall).
3. State the file name and its timestamp. If the newest file is older than about 1 hour, say so and ask whether it is the right one before reviewing.
4. Review the image against the step the user named (or the step in progress in the conversation). Say what the image shows, whether it matches what the step expects, and what is wrong or missing. If no step is known, ask which one.
5. Read only the screenshots. No other operations allowed.

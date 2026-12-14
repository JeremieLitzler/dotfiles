---
name: pick-repos-to-clone
description: Refresh ACTIVE-REPOS.md from GitHub, list the repos owned by the user or by Church-of-God-The-Eternal that are not yet cloned in the repos folder (default /e/Git/GitHub) from most recently pushed to oldest, let the user tick the ones they want with a checkbox question (or in the file itself when the list is long), then clone the ticked repos after confirmation. Use whenever the user wants to pick, tick, choose or clone repos missing from their local repos folder, set up a new machine's repos, or mentions ACTIVE-REPOS.md, generate-active-repos.sh or clone-ticked-repos.sh, even if they do not name this skill.
---

# pick-repos-to-clone

Help the user choose which of their GitHub repos, and of the `Church-of-God-The-Eternal` account's repos, to clone locally, using the two chezmoi-managed scripts that already do the heavy lifting. The skill's job is only the interactive part between them: show what is missing, collect the ticks, confirm, clone.

The repos folder is `$REPOS_DIR` (default `/e/Git/GitHub`). It holds `ACTIVE-REPOS.md` and the clones. A repo clones into a folder named after it, except `Church-of-God-The-Eternal/<name>`, which clones into `coge-<name>` (the rule lives in `repo_folder` in both scripts). Run everything with the Bash tool (Git Bash on Windows).

## 1. Locate the scripts

Prefer the applied copies, fall back to the chezmoi source:

```bash
S=~/scripts
[ -f "$S/generate-active-repos.sh" ] || S=~/.local/share/chezmoi/home/scripts
GEN="$S/$( [ -f "$S/generate-active-repos.sh" ] && echo generate-active-repos.sh || echo executable_generate-active-repos.sh )"
CLONE="$S/$( [ -f "$S/clone-ticked-repos.sh" ] && echo clone-ticked-repos.sh || echo executable_clone-ticked-repos.sh )"
```

If neither exists, stop and say so.

## 2. Refresh ACTIVE-REPOS.md

```bash
bash "$GEN"
```

This rewrites `ACTIVE-REPOS.md` with the 100 most recently pushed repos owned by the user or by `Church-of-God-The-Eternal` (newest first), tags each cloned one `(already cloned)`, and keeps existing ticks. It needs `gh` to be authenticated; if it fails, show the error and stop.

## 3. List the candidates

Candidates are unticked lines not tagged `already cloned`. The file order is already newest first, so keep it:

```bash
cd "${REPOS_DIR:-/e/Git/GitHub}"
grep -E '^- \[ \] \[' ACTIVE-REPOS.md | grep -v 'already cloned'
```

Also note repos that are ticked but not cloned yet (`grep -iE '^- \[x\] \[' ACTIVE-REPOS.md | grep -v 'already cloned'`): they will be cloned anyway, so leave them out of the question and mention them in the confirmation step.

- **No candidates:** say every listed repo is cloned or ticked, then go to step 5 if some ticked repos are still not cloned, otherwise stop.
- **Otherwise:** go to step 4a. One checkbox prompt holds at most 4 questions of 4 options (16 options), so with more than 16 candidates the 16th option becomes a way out to the file.

## 4a. Ask with checkboxes

With 16 candidates or fewer, show them all. With more than 16, show the 15 most recent and make the 16th option (last option of the last question) exactly: "I'll tick any repo not in the 15 most recent in ACTIVE-REPOS.md." so the user can still reach the older ones.

Call AskUserQuestion with `multiSelect: true`, splitting the options in order into questions of up to 4 each (at most 4 questions). Per the user's global rules, number each question and name the subject, for example "1. Which of these repos (newest pushes) should be cloned?", "2. Which of these older repos should be cloned?".

- Option `label`: the repo name without the owner (keep it short); for a `Church-of-God-The-Eternal` repo, use its folder name `coge-<name>`.
- Option `description`: push date, tags and description from the line, e.g. `2026-11-26 (private): Database for the Tenant Bills App`.
- A question needs at least 2 options: if the last chunk holds a single repo, add an option "None of these".

Then tick each chosen repo in `ACTIVE-REPOS.md`, matching the exact `owner/repo` so similar names are not touched:

```bash
sed -i 's#^- \[ \] \[OWNER/REPO\]#- [x] [OWNER/REPO]#' ACTIVE-REPOS.md
```

If the user picked the "I'll tick any repo..." option, go to step 4b. Otherwise, if nothing was chosen, say so and stop.

## 4b. Let the user tick older repos in the file

Only when the user picked the "I'll tick any repo..." option. Tick their checkbox picks first (step 4a), then give the full path of `ACTIVE-REPOS.md` and ask them to change `- [ ]` to `- [x]` on any other repos they want, then reply when done. Wait for that reply before going on; do not tick anything else yourself.

## 5. Confirm, then clone

List the repos that are ticked and not cloned yet (the `grep -iE '^- \[x\] \[' ... | grep -v 'already cloned'` from step 3, re-run now). Ask with AskUserQuestion whether to clone them (a. clone now, b. not now). Cloning downloads into the repos folder, so the user confirms first.

On yes:

```bash
bash "$CLONE"
```

The script skips folders that already exist. Report which repos were cloned and any `git clone` errors (e.g. access to a private repo).

Create a pull request from the current branch after evaluating its contents with the human. Merging is `/close-pr`.

**Usage:** `/open-pr`

Aborts if the current branch is `main`.

## Step 1 — Verify branch

Run:

```bash
rtk git status
```

If the current branch is `main`, stop and tell the user: "Already on main — check out a feature branch first."

## Step 2 — Evaluate commits

Run in parallel:

```bash
rtk git log main..HEAD
rtk git diff main...HEAD
```

From these, extract:

- **Commits**: list of subject lines (most recent first)
- **Files changed**: list with a one-line summary of what changed in each
- **Overall purpose**: one sentence describing what this branch achieves

Present the evaluation to the user in this format:

```plaintext
Branch: <branch-name>
Commits (<N>):
  - <subject>
  - …

Files changed:
  - <file> — <what changed>
  - …

Summary: <one-sentence purpose>
```

Take the issue number from the branch name (`docs/8-state-management` gives #8) and add to the evaluation: `Issue link: Closes #N`. Use `Refs #N` only when the user says so or that the work clearly requires another issue to complete. With no number in the branch name, ask which issue, if any. The PR body always ends with the issue link line when there is an issue.

## Step 3 — Human review: pre-check PR to create

Wait for explicit approval or corrections, including the issue link keyword, before proceeding to Step 4. Apply any changes the user requests to the draft title/body.

## Step 4 — Create the pull request

Derive a PR title from the branch commits (use the evaluation summary if a single-commit branch, otherwise synthesize from all subjects).

Write the body with the `mattpocock-skills:pr` skill (Skill tool): its sections are the body. After them, add the issue line (`<Closes|Refs> #N`) and the footer `🤖 Generated with [Claude Code](https://claude.com/claude-code)`, in that order, each on its own line.

Run:

```bash
rtk gh pr create --title "<derived title>" --body "$(cat <<'EOF'
<body from the pr skill>

<Closes|Refs> #N

🤖 Generated with [Claude Code](https://claude.com/claude-code)
EOF
)"
```

Report the PR URL to the user and continue with Step 5.

## Step 5 — Sonar quality gate

Wait for the analysis of the latest pushed commit:

```bash
rtk gh pr checks --watch
```

Then read the results with the `sonarqube` MCP tools, on two scopes: **new code** (query with the PR key from `list_pull_requests`) and **overall code** (query the main branch, with neither `branch` nor `pullRequest`).

Both scopes must meet every limit:

- Open issues (bugs, vulnerabilities, code smells): 0
- Security hotspots left to review: 0
- Duplication: at most 0.5 % (`new_duplicated_lines_density` for new code, `duplicated_lines_density` for overall code)
- Coverage: more than 90 % (`new_coverage` for new code, `coverage` for overall code)
- New code only: the project quality gate status is `OK`

These limits apply even when the Sonar quality gate is looser and reports `OK`.

On failure, list the findings, fix them on this branch, commit, push and run Step 5 again. Overall code numbers only move after merge, so for overall findings report which ones the branch fixes and ask the user about any that remain. Never pass the gate with `NOSONAR`, exclusions or issue status changes. If a finding cannot be fixed, stop and ask the user. Security hotspots are reviewed by the user.

If the repo has no Sonar project or there is no analysis result, warn the user that the gate was **not checked** and continue.

Report the gate result and the PR URL, then stop. Merging is `/close-pr`.

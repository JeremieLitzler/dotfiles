---
name: grilling-rounds
description: Run a grilling session as rounds kept in GRILLING-ROUND-vXX.md view files the user sees in VS Code, asking up to four questions per AskUserQuestion call. Use whenever a grilling session starts — immediately after invoking `grilling`, `grill-me`, or `grill-with-docs`.
tools: Bash, Read, Write, Edit, AskUserQuestion, Agent
---

# Grilling Rounds

A grilling session asks its questions **four at a time**, and keeps each round in a **view file** the user keeps open in VS Code while answering. The view file shows the whole round (what is settled, every question, its diagram, the answers so far); the user answers through `AskUserQuestion`, or in plain chat for an open question, and may also write in the view file. A round holds up to four questions, so one round is one dialog.

The view files are the working medium, not the record: once the grilling is settled they are deleted. `GRILLING-SUMMARY.md` stays as the record, except in a repo with ADRs or a glossary, where the lasting decisions move into them and the summary goes in a comment on the issue the grilling is about (see "Ending").

Ignore `grilling` chat template ("Format a round like so: ❓ **Q1** …"). Keep its *method* — design tree, frontier, one round at a time, a recommendation on every question, finding facts yourself.

This skill is invoked **immediately after** `grilling`, in the same turn, before producing any output. It never invokes `grilling` itself, and it never chooses the grill variant — `/grill-me` or `/grill-with-docs` has already decided that by the time this runs.

## Setting up the session

Do this once, before writing round v01.

**1. Pick the destination.** Relative to the current repo root:

| Condition | Directory |
| --- | --- |
| `conversations/` exists | `conversations/YYYY-MM-DD-<slug>/` |
| else `docs/` exists | `docs/grillings/YYYY-MM-DD-<slug>/` |
| else | `grilling-sessions/YYYY-MM-DD-<slug>/` |

`YYYY-MM-DD` is the session's **start** date, fixed at v01 and never recomputed — even if the session resumes days later.

Outside a git repository, the destination is the `my-claude-conversations` archive instead. Locate it the way `save-session` does: look for the clone under `D:/Git/GitHub` or `E:/Git/GitHub`, cloning it there if missing. It has a `conversations/`, so rounds land in `<archive>/conversations/YYYY-MM-DD-<slug>/`.

**2. Derive the slug** from the conversation — the subject or feature being grilled, kebab-cased. Ask for it outright only when there is nothing to derive from.

**3. Confirm in one `AskUserQuestion` call** carrying two questions: the directory (all three options, detected one first) and the slug. Outside a repo there is nothing to choose, so drop the directory question and ask only the slug, stating the destination in it.

**4. If the chosen folder already exists** and contains `GRILLING-ROUND-*.md`, **resume it** to avoid duplicate. Read every view file in order, rebuild what is settled from the user's actual answers, and continue with the first unanswered question, or the next round.

If the folder holds only `GRILLING-SUMMARY.md` (the rounds were deleted), that session is settled. Do not resume it: tell the user, and start a new folder only if they want to reopen the topic.

## The copy and the diff

The user may write anywhere in a view file: a comment under a Settled line, a longer answer, a remark between questions. Every such line is an input, wherever it sits.

After each write or edit of a view file, save one **copy** of it to `~/.claude/projects/<project>/grilling-copies/<session-folder-name>/`, where `<project>` is the folder of the current project under `~/.claude/projects/` (the one holding `memory/`). The copy survives reboots and stays out of the repo.

Before each edit of a view file, and when the user says they answered or commented, **diff** the view file against its copy (`git diff --no-index <copy> <view file>`). Every line the user added or changed is an input to classify (see "Classifying an input"). When the copy is missing, reread the whole view file instead.

## Writing a round

One view file per round: `GRILLING-ROUND-vNN.md`, zero-padded, starting at `v01`. Your edits to it after the first write fill answer slots only; the user's own text in it stays as they wrote it.

Write it in **the language the user is writing in**, fixed at v01 and held for the whole session. Technical terms stay in English.

Each view file carries, in this order:

1. `# Grilling round vNN — <subject>`
2. `## Settled in vNN-1` — what the previous round's answers closed, one short line each. This is where the user catches a misread answer, so state the decision as you understood it, not just the option letter.
3. `## Reopened` — which earlier questions came back and why. Omit when empty.
4. The questions.

Each question takes this shape:

```markdown
## Q<n> - <title>

<body, including options as a lettered list where there are options>

➡️ Recommendation: <your recommended answer, with the reasoning that makes it a recommendation>

### Answer to Q<n>
```

A question about a flow, a state or a screen carries a mermaid diagram (flowchart, state diagram) or an ASCII mockup in its body, so the user answers from a picture rather than a paragraph. Keep the prose around it short.

**Every question carries a `➡️ Recommendation:`**, confirmations included. The recommendation names the **simplest option that does the job**. When it recommends more than that, it states what the extra buys and for which real use.

**A recommendation that reverses a settled decision says so** and names it, in this grilling or an earlier one: "This reverses breakdown Q30b". A Settled line that shortened the decision is exactly where such a reversal hides.

**Numbering is continuous across the whole session** — v01 has Q1–Q4, v02 continues at Q5. Letter suffixes (`Q30`, `Q30b`) are reserved for a re-ask pair, so a question and the decision it reopens read as linked.

**One decision per question number.** A related decision takes the next letter suffix, with its own answer slot. A decision without its own answer slot does not get answered.

Then open the view file with `code <path>`, and say in chat in one line: its full path and its question count. Run `code <path>` again after every later write to the view file, so it stays in front of the user.

## Asking the questions

Ask the round's questions **four per call**:

```mermaid
flowchart TB
    W[Agent writes the round to a view file, opened in VS Code] --> A[One AskUserQuestion call: up to four questions, recommended option first in each]
    A -->|Human answers| U[Agent writes all the answers into the view file and reopens it]
    U --> N{Questions left in the round?}
    N -- yes --> A
    N -- no --> R[Next round]
```

- **Questions with options**: one `AskUserQuestion` call holding up to four of them. Each question's text starts with `Q<n> - <title>` and stands on its own (the dialog may hide the view file). 2 to 4 options, the recommended one first with "(Recommended)" at the end of its label. The user can answer "Other" with free text.
- **A question with no natural options**: ask it in plain chat, `Q<n> - <title>` first, and wait for the reply, where a long answer, `@` mentions and skills are easy to write. It is not part of a dialog call.

After each call, diff the view file once (see "The copy and the diff"), write every answer under its `### Answer to Q<n>` with `Edit`, refresh the copy, run `code <path>`, and classify the answers.

## Classifying an input

Classify each answer and each line the diff found:

- **Itself a question** ("SPI ?", "what if I… ?") — not settled. Answer it under its own new number, and re-ask the original decision under a **second** new number with its own answer slot. Answering without re-asking loses the decision.
- **Contradicts an earlier answer** — reopens that branch, **narrowed**. The contradiction already says which options died; restate only what is still live, naming what it eliminated and why.
- **Addresses a different decision than the one asked** — split it. Fold the volunteered content into whichever decision it actually bears on, reopening that one if it was settled; re-ask the unanswered question **verbatim** under a new number.
- **A comment on a Settled line or a fact** — a correction reopens that decision; an agreement settles it.
- **Settled** — record it in the next round's `Settled` section.

When the round's last question is answered, recompute the frontier from the user's answers themselves (not from your own `Settled` recaps, which are exactly what a misread answer is hiding in) and write the next view file.

## With-docs sessions

When `grill-with-docs` ran, `domain-modeling` is active and produces ADRs and a glossary. Those are **in addition to** the view files, never a replacement: a view file records a decision *being made*, an ADR records it *once made*.

They live in different places. ADRs and `CONTEXT.md` go wherever `domain-modeling` normally puts them — the repo's own doc layout. The session folder holds only view files (until they are deleted) and the summary, and links out to them. If the repo has no doc layout, say so and offer a fallback rather than inventing one.

## Ending

When the frontier is empty, write `GRILLING-SUMMARY.md` in the session folder **first**, in three parts:

1. **Shared understanding**: open with one mermaid diagram of the outcome (the flow, states or pieces decided), then a short prose restatement — what a reader needs six months later, including *why* things changed from the starting proposal. A few paragraphs, not pages.
2. **Decision index** — a flat list, instead of a table for readability, in a Markdown editor, with one line per decision: the question number, the round it was settled in, and the decision.
3. **Rejected alternatives** — a flat list, for readability, one line per option that lost: the question number, the option, and the reason it lost, in the user's words where they gave one. This is the only trace of the rounds once they are deleted, so keep every option the user actually weighed; skip options that were never seriously contested.

Flag anything that was never grilled but had to be decided to produce the artefact, so the user can object before it exists.

**Review before the user does.** Dispatch one fresh sub-agent (`Agent` tool) with the session folder path. It reads every view file and the summary, and reports each place where a Settled line or the summary misstates or leaves out an answer, a reversal went unnamed, or a user input is missing from the summary. Fix what it confirms, and mention in chat what changed.

Then write to chat **one** question: does the summary match your understanding? Corrections edit `GRILLING-SUMMARY.md` in place and do not open a new round, unless a correction reopens a real decision.

**Once the user confirms the summary matches, delete every `GRILLING-ROUND-*.md` in the session folder and the session's folder under `grilling-copies/`.** If a correction reopens a decision, keep the rounds and continue the loop; delete only when the confirmation is clean. Tell the user in one line that the rounds were deleted.

What happens to `GRILLING-SUMMARY.md` depends on where the session lives:

- **A repo with ADRs or a glossary** (`docs/adr/`, `GLOSSARY.md` or `CONTEXT.md`): the summary is temporary. Move each decision the code will not show and that matters for how the app works into an ADR, the glossary or the doc of that area; leave the rest to the code and git history. Post the whole summary as a comment on the issue the grilling is about (ask which issue when there is none, and offer to create one), after the user approves the comment. Then delete the session folder. Never commit the folder.
- **Anywhere else** (the `my-claude-conversations` archive, a repo without ADRs or a glossary): the summary stays in the folder as the record.

The job ends there. Producing a spec, tickets, or the implementation is a separate ask — `to-spec`, `to-tickets` and `implement` exist for that. Name them as the next moves and stop.

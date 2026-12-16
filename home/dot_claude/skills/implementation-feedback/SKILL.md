---
name: implementation-feedback
description: Turn the findings of a code review into decisions the user takes in chat, one question at a time, before the pull request is opened. Use at the end of an implementation, right after `/mattpocock-skills:code-review` (for example at the end of `/mattpocock-skills:implement`), whenever the review reports smells, "possibly wrong" or "not asked for" findings, or any judgment call. Also use when the user says "implementation feedback", "feedback on the review" or "let's go through the review findings". Do not wait to be asked when the repo's AGENTS.md or CLAUDE.md forbids the pull request until this has run.
---

# Implementation feedback

A code review can end with findings that could be defects: smells, things the spec did not ask for, decisions the implementer made alone. They are the user's to settle, and cheapest to settle now. This skill settles them in chat and leaves no file in the repo.

## 0. Gate

Check that `docs/agents/domain.md` exists at the repo root. If it does not, stop: tell the user to run `/mattpocock-skills:setup-matt-pocock-skills` first, because sections 1 and 3 rely on the issue tracker and domain docs it records. Read `docs/agents/domain.md` and `docs/agents/issue-tracker.md` before going on.

## 1. Sort the findings

Run `/mattpocock-skills:code-review` if it has not run on the branch. Then sort every finding:

- **Defect** (a bug, a failing criterion, a documented standard broken with no judgment involved): fix it now, with a test where one fits. Not a question.
- **Judgement** (every other finding, however small: a rename, one obvious fix, several real options, user-facing wording, behaviour the spec leaves open, a rule that contradicts a written decision): goes to the drill of section 2.

If nothing is a judgement, say so in one line and stop.

Find facts yourself before asking: read the code, the docs and the ticket, run the check if it is cheap. Never ask what the repo can answer.

Cite code as clickable `path/to/file.ts:42` (with the line), in chat and in options.

## 2. The drill

Open with two lines in chat: what was built, and the defects already fixed. Then one judgement at a time, each carrying the context to decide alone:

- Print in chat first, in this order: the `file:line`, what the code does now, what the finding says, and what changes for the user if they accept it. A reader who has not seen the review decides from this text alone.
- A flow, state or screen gets a mermaid diagram or ASCII mockup in a scratchpad `.md` file, opened with `code <path>`; give its full path.
- Then one `AskUserQuestion`: up to four options, the recommended one first with "(Recommended)". The user can always answer "Other".
- Challenge drift: an answer that contradicts the ticket or a doc gets a narrowed follow-up question quoting the fact. Do not refuse, do not silently accept.

No code, doc, ticket or PR change while the drill is open.

## 3. Apply the decisions

Then, in order: the agreed code changes (tests first where a seam exists), the docs, then the full test suite, typecheck and lint once. Commit to the branch.

- A line goes to an ADR, the glossary (where `docs/agents/domain.md` puts them) or the doc of that area only for a reason or an invariant the code cannot show: why a choice beat another, a rule that spans several files, a gotcha no single file confesses. Before writing, name the file or test that already shows the fact; when one does, leave the line out. A reason that belongs to one file goes in a one-line comment in that file. Signatures, constants, versions, paths, status codes, message formats and issue numbers go stale in a doc: leave them to the code.
- A decision deferred to another ticket gets a comment on that ticket and a pointer comment in the code.
- Text that leaves the repo (ticket comments, new issue bodies) is drafted in a scratchpad `.md` opened with `code <path>`, and posted only after the user's go-ahead. A push and the pull request need it too.

## 4. Review again

Once the commit is made, run `/mattpocock-skills:code-review` one more time on the branch. Fix its defects, and take its judgements through section 2. This pass is the last; a third review is the user's to ask for.

When the user asks for the pull request, add two lines to its body: the decisions taken and where each one now lives.

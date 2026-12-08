---
name: project-timeline
description: Order the build of a new app or feature screens first, on a dummy data file, before domain logic and persistence. Use whenever a project is broken down into features, specs or tickets (a functional breakdown, `to-spec`, `to-tickets`, a roadmap, "what do we build first"), and whenever a ticket order is proposed for an app with a UI.
# The switch: true = only when the user types /project-timeline; false = Claude may also load it on its own.
# true for now: on its own, it silently overrides the vertical slices of /to-tickets (eval of 2026-12-08).
disable-model-invocation: true
---

# Project timeline

Build what the user sees first, on fake data, so the model is checked on screen before any logic or storage depends on it.

```mermaid
flowchart LR
    D[1. Dummy data file] --> S[2. Screens on the dummy data]
    S --> C{By-eye check}
    C -- model wrong --> SP[Update the spec first] --> D
    C -- looks right --> L[3. Domain logic]
    L --> P[4. Persistence and sync]
    P --> R[5. Real data replaces the dummy file]
```

## Rules

1. **The dummy data file comes first.** One file in the final data shape (for example a JSON period file) holding realistic values, edge cases included. Every screen reads it until persistence exists.
2. **Screens come before domain logic and persistence.** Each screen ticket ends with a by-eye check: the user opens the screen on the dummy data and confirms it shows what they expect. Domain and persistence tickets are ordered after the screens that need them, never before.
3. **A model change found on screen updates the spec first.** When a screen shows that the data shape or a rule is wrong, change the spec (and the dummy file) before any ticket that builds on it, then re-order the remaining tickets.

## Why

In `tenant-bills-app` (v1, 2026), the backend was built first. The period file model was rewritten midway (#57, replaced by #106) once screens finally showed it, screens arrived after the logic they needed, and some tickets got cancelled because the logic they built was no longer wanted. Screens on dummy data would have shown the model problems in the first week.

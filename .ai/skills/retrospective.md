---
skill: retrospective
category: meta
inclusion: always
required: false
---

# Retrospective

**Status**: ALWAYS active. Triggered explicitly by the user, not auto-fired.

A structured look-back over a session, week, or milestone. Produces actionable updates
to memory and skills — not a status report.

---

## When to run

The user says: "Run a retrospective on this session", "Weekly retro", or "Retro this milestone".

Do NOT run retrospectives unprompted. Use sparingly so the practice stays valuable.

---

## What a retrospective produces

Always these four outputs, in order:

1. **What worked** — 2–4 concrete bullets referencing specific files/decisions
2. **What didn't** — 2–4 bullets, each naming the cost (lost time, wrong direction, broken trust)
3. **Proposed updates** — ONE concrete change per "didn't work" item (diff + trade-off; user approves each individually)
4. **Open questions** — things to resolve in the next session

---

## How to gather evidence

Don't retrospect from memory alone — read the receipts.

For session retro: `.ai/log/current.md` entries + `.ai/memory/corrections.md` newest entries + files touched + any failures.

For weekly retro: last 7 days of log + `docs/change-history/` + diff of `.ai/memory/*.md`.

---

## Output format

Single markdown response, not a written file unless the user asks. The user reviews on screen and says "approve N, modify M, skip K". Then the agent applies.

---

## Anti-patterns

- **Don't run unsolicited.** This is an explicit-trigger skill.
- **Don't produce vague themes.** "We should communicate better" is not actionable.
- **Don't combine session + weekly retros.** Different scopes; run separately.
- **Don't propose more than 5 updates per retro.** Narrow the window if you'd have more.

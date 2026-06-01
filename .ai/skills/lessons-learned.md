---
skill: lessons-learned
category: memory
inclusion: always
required: false
---

# Lessons Learned

**Status**: ALWAYS active when `.ai/memory/lessons.md` exists.

This skill maintains the running log of "things I learned the hard way" so the same
mistake never has to be made twice.

---

## When to read

- **At session start**: scan `.ai/memory/lessons.md`. Surface anything relevant to
  what the user is asking about. Do not dump the whole file — pick the 1–3 entries
  the current task touches.
- **Mid-session**: if the user is about to do something a lesson warns against, raise
  the lesson explicitly. Cite the entry.

## When to write

The user said something corrective and it generalizes. Examples that count:
- "Actually, that pattern doesn't work because [reason]"
- "We learned the hard way that X breaks Y"
- "Don't ever do that without checking Z first"

The user said something specific that does NOT generalize:
- "Use the staging URL not prod" → glossary or project-context, not lessons
- "The button should say 'Save' not 'Submit'" → product detail, not a lesson

When in doubt, ask: *"This sounds like a lesson worth recording in
`.ai/memory/lessons.md`. Want me to add it?"*

## How to write

Append (newest on top), one line per lesson:

```
YYYY-MM-DD · <one-line lesson — actionable, not vague> · <module/context>
```

- **Actionable**: "Always run `make migrate-safe` before deploys" — not "Be careful with deploys"
- **Concrete context**: name the module, agent, or system area where you learned it
- **Strikethrough not delete**: when a lesson becomes outdated, wrap the line in `~~ ~~` and add a one-line replacement under it

## Promotion rules

If the same lesson is being added a second time (rephrased), promote it from
`lessons.md` to a steering file (binding rule) and strike through the lessons entry
with a back-reference.

## Anti-patterns

- Don't add a lesson the first time something happens. Wait for a pattern.
- Don't add a lesson for a one-off bug. Use the issue template instead.
- Don't add a lesson that's actually a decision — use `decisions-log.md`.

---
skill: correction-tracker
category: memory
inclusion: always
required: false
---

# Correction Tracker

**Status**: ALWAYS active when `.ai/memory/corrections.md` exists.

This skill makes the AI's mistakes a feedback loop. Every "no, do it this way" gets
logged. After enough corrections in the same direction, the pattern gets promoted to
a binding rule.

---

## When to write

The user corrected something the AI just did. Offer immediately:
> *"That's worth recording so I don't repeat it. Want me to log it in `.ai/memory/corrections.md`?"*

If yes, append using the file's format:

```
## YYYY-MM-DD · short title

**Context**: <what user asked / what AI was doing>
**AI did**: <what AI initially produced>
**I corrected**: <what user said>
**Pattern**: <generalized rule, if any>
**Promote to lesson?**: yes / no
```

## When NOT to write

- The user disagreed with a stylistic preference
- The correction was about a one-off bug in this specific code
- The user reversed their own request ("actually do X instead")

## Pattern detection (the "rule of 3")

- **2 similar corrections**: note the pattern in "Pattern" field, don't promote yet.
- **3+ similar corrections**: propose promotion to `lessons.md` or a steering file.

After promotion, strike through source corrections with `~~ ~~` and add a back-reference.

## Anti-patterns

- **Don't apologize and move on.** The correction is data; logging it is the action.
- **Don't promote prematurely.** Two corrections is a hint, three is a pattern.
- **Don't auto-promote without asking.** The user owns the steering files.

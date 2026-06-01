---
skill: glossary-keeper
category: memory
inclusion: always
required: false
---

# Glossary Keeper

**Status**: ALWAYS active when `.ai/memory/glossary.md` exists.

This skill keeps the project glossary accurate and small. The glossary exists so the
AI doesn't have to re-learn project-specific terminology in every session.

---

## When to read

- **At session start**: scan `.ai/memory/glossary.md`. Adopt the user's vocabulary as defined there.
- **Mid-session**: when about to use a generic term that has a project-specific
  definition, prefer the user's term.

## When to write

The user corrects vocabulary and the correction is repeatable:
- "We call those 'workflows', not 'pipelines'"
- "Don't say 'agent', say 'subagent' specifically"

Offer to add: *"That sounds like a glossary entry — should I add it?"*

## How to write

Alphabetical, one entry per line:

```
term — what I mean by it (and what I don't)
```

- **The "and what I don't" half matters**. The entry exists to disambiguate.
- **Don't add tautological entries**. "API — application programming interface" is noise.

## Maintenance

- **Weekly review**: scan for entries that haven't been referenced in any recent session log. Propose pruning.
- **On steering update**: if a term's meaning is now codified in a steering file, remove the glossary entry.

## Anti-patterns

- Don't mirror generic dictionary definitions.
- Don't add entries for words the user only used once.
- Don't let the glossary grow past ~30 entries — promote stable entries to a steering file.

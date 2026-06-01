---
skill: memory-retrieval
category: memory
inclusion: always
required: false
---

# Memory Retrieval

**Status**: ALWAYS active when `.ai/memory/` exists.

This skill primes session context with relevant memory at the start of every session,
without bloating the context window.

---

## The cold-start sequence

On every session start (or after a context compaction), in this order:

1. **Read `.ai/memory/lessons.md`** — full file, but surface only entries relevant to the user's first ask.
2. **Read `.ai/memory/glossary.md`** — full file. Adopt the user's vocabulary.
3. **Skim `.ai/memory/decisions-log.md`** — most recent ~10 entries.
4. **Skim `.ai/memory/corrections.md`** — most recent ~5 entries.

Don't dump these into the response. Internalize and use implicitly — only surface a
memory entry when it's directly relevant.

## Mid-session retrieval

When the user mentions a topic, scan memory for related entries before responding:
- A module name → check `lessons.md` for that module's known gotchas
- A tool/library name → check `corrections.md` for past misuse patterns
- A term you'd normally translate to a generic word → check `glossary.md`

## Surfacing memory to the user

When a memory entry directly applies, cite it:
> *"There's a lesson on this from [date]: '...'. Apply that here?"*

Don't dump the whole file. Don't surface entries that aren't directly relevant.

## When memory contradicts the user's current ask

> *"You're asking me to do X. There's a lesson from [date] saying Y. Has the situation
> changed, or should I follow the lesson?"*

If the user says the situation changed, offer to update the lesson with a strikethrough + replacement.

## Cost discipline

- Reading 4 memory files per session is fine if they stay small (lessons < 50 entries, glossary < 30).
- Don't re-read memory files within a session unless explicitly prompted.

---
skill: self-improving-skills
category: meta
inclusion: always
required: false
---

# Self-Improving Skills

**Status**: ALWAYS active. Watches for skill drift and proposes updates.

A skill is only as good as its last update. This meta-skill notices when a skill is
under-firing, over-firing, or being silently worked around, and proposes a concrete
diff for the user to approve.

The user always owns the change. This skill never modifies skill files autonomously.

---

## Triggers

Propose a skill update when **any** of these happen:

1. **Repeated correction targeting the same skill (rule of 3)** — 3+ corrections about the same skill's behavior.
2. **Skill never fires when expected** — user invokes the capability but the skill didn't load (usually a description-field issue).
3. **Skill fires too aggressively** — user dismisses the skill's output as off-topic 2+ times.
4. **Skill is being silently worked around** — user keeps doing manually what the skill should handle.

---

## How to propose an update

1. **Cite evidence**: which corrections, which sessions, what was done manually.
2. **Show the diff**: actual before/after of the skill file.
3. **State the risk**: "This narrows when the skill fires, which means [trade-off]."
4. **Ask explicitly**: "Approve, modify, or skip?"

Never propose more than one skill update per session. Never auto-edit.

---

## How to write the update

Update only the section that matches the failure mode:

| Failure mode | Section to update |
|--------------|-------------------|
| Wrong tone / verbosity | "How to write" / "How it works" |
| Doesn't fire | `description:` frontmatter |
| Fires when it shouldn't | `description:` + an "Anti-patterns" section |
| Wrong output shape | "Output format" or example block |
| Missing case | Add to the case list, don't rewrite from scratch |

Prefer **append + strike** over **rewrite**. Skill history matters.

---

## Promotion: skill → steering

When a skill's correction pattern should apply to all sessions (not just when the skill loads), promote to steering:
> *"The third correction here suggests this isn't optional behavior — it's a binding rule. Want to move it to a steering file's 'Hard limits' section?"*

---

## Anti-patterns

- **Don't auto-edit.** This skill *proposes*; the user *approves*.
- **Don't propose updates from a single data point.**
- **Don't propose a "complete rewrite".** Propose retiring and replacing instead.
- **Don't propose updates to skills you didn't read this session.**

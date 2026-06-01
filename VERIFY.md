# Verify Your AI Template

Run these checks after extracting the ZIP and opening your AI tool.

---

## File Structure Check

Confirm these exist in your project root:

```
✓ .ai/steering/project-context.md
✓ .ai/steering/agent-behavior.md
✓ .ai/knowledge/context.md
✓ .ai/knowledge/brand-identity.md
✓ .ai/log/current.md
✓ .ai/manifest.json
✓ .antigravity/steering/
```

---

## AI Tool Checks

### Antigravity

- Open Antigravity. Steering files in `.antigravity/steering/` are loaded automatically.
- Ask: *"What project am I working on?"*
- → Expected: reads from `.antigravity/steering/project-context.md`
- Ask: *"What skills are active?"*
- → Expected: lists skills from the steering files

---

## Knowledge Base Check

Ask your AI tool:

> "Read `.ai/knowledge/context.md` and tell me what you find."

Expected: it reads and summarises the file (it will be mostly empty placeholders — that's fine).

Then ask:

> "What should I fill in first to make the knowledge base useful?"

Expected: it lists the TODO placeholders and prioritises the most impactful ones.

---

## All good?

If the AI responds with project-specific context (not generic answers), the template is working.

Next step: fill in `.ai/knowledge/context.md` with what the project actually does.

*Generated 2026-06-01 · NearMint*

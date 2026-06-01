# Diagram Generation

Generate draw.io compatible XML diagrams on demand.

---

## Brand Color Palette

| Color | Hex | Use for |
|-------|-----|---------|
| Primary | `#064e3b` | Main elements, headers, key flows |
| Accent | `#10B981` | Highlights, important connections |
| Success | `#059669` | Completed, active, healthy |
| Warning | `#D97706` | In-progress, attention needed |
| Error | `#E11D48` | Failed, blocked, critical |
| Neutral | `#475569` | Secondary elements, borders |

---

## Audience-Aware Layouts

| Audience | Style |
|----------|-------|
| Executive | High-level, no implementation detail, max 8 boxes |
| VP | Business context + architecture, 1 level deep |
| Architect | Full detail, all layers, connection labels |
| Developer | Code-level, specific APIs, edge cases |

---

## Template Prompt

> Based on `.ai/knowledge/context.md` and project understanding, generate a draw.io XML file with [N] tabs:
> - Tab 1: [description]
> - Tab 2: [description]
> Target audience: [Executive / Architect / Developer]
> Save to: `brain/[filename].drawio`

---

## Rules

- Use brand colors from the palette above
- Modern style: rounded corners, clean lines, subtle shadows
- Max 4 colors per diagram
- Label all connections
- Include a legend for non-obvious shapes

# Presentation Generation

Generate self-contained HTML presentations on demand.

---

## What Gets Generated

Single `.html` files in `docs/presentations/`:
- No external dependencies
- Works offline
- Prints to PDF via browser (File → Print → Save as PDF)
- Brand colors from `.ai/knowledge/brand-identity.md` applied automatically

---

## Available Templates

| Template | Command | Output |
|----------|---------|--------|
| Status Update | "create a status update presentation" | Sprint summary |
| Architecture Overview | "create an architecture presentation" | System design |
| Sprint Review | "create a sprint review" | Velocity + achievements |
| Project Pitch | "create a project pitch" | Problem/solution/ask |

---

## How to Generate

1. The agent reads `.ai/knowledge/context.md` for project facts
2. Reads `.ai/log/archive/` for sprint data (if applicable)
3. Reads `.ai/knowledge/decisions/` for architecture content
4. Builds a complete HTML file using the presentation template
5. Saves to `docs/presentations/YYYY-MM-DD-[type].html`

---

## Customisation

Modify `docs/presentations/_template.html` to change:
- Layout and number of slides
- Default content structure
- CSS variables (colors, fonts)
- Print/PDF formatting

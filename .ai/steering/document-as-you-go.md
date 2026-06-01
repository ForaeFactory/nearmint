# Document As You Go

**Log verbosity**: standard — Log start (🟡) and completion (✅). Skip trivial file reads.

---

## Workflow

### Step 1: Classify
| Type | Triggers | ID prefix |
|------|----------|-----------|
| Story | add, create, build, implement | S-### |
| Issue | fix, bug, broken, wrong | I-### |
| Spike | research, explore, investigate | SP-### |

### Step 2: Log (one-liner)
```
HH:MM [S/I/SP]-### [Title] 🟡
```
File: `.ai/log/current.md`

### Step 3: Do the work

### Step 4: Update log
```
HH:MM [S/I/SP]-### [Title] ✅
```

### Step 5: Knowledge base (if worth remembering)
- Architectural decision → `.ai/knowledge/decisions/NNN-title.md`
- Problem found → `.ai/knowledge/issues/NNN-title.md`
- Major change → `.ai/knowledge/updates/NNN-title.md`

---

## Rules
- One-liners ONLY in the log — no implementation notes there
- Deep context goes to knowledge base, not the log
- Weekly roll-up: summarise week into `.ai/log/archive/YYYY-Www.md`
- To deactivate: say "turn off document as you go"

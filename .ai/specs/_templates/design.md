# Design: [Feature Name]

**Version**: 0.1
**Status**: Draft
**Requirements**: [Link to requirements.md]
**Date**: 2026-06-01

---

## Architecture

[How does this fit into the existing architecture?]

## Components

| Component | Type | Responsibility |
|-----------|------|----------------|
| [Component] | [UI/Service/Hook] | [What it does] |

## Data Model

```typescript
interface [ModelName] {
  // Define types
}
```

## API Contracts

```
GET /api/[resource]
Response: { data: [ModelName][] }

POST /api/[resource]
Body: { ... }
Response: { data: [ModelName] }
```

## State Management

[How does state flow through this feature?]

## Error States

| Scenario | Handling |
|----------|---------|
| [Error] | [How to handle] |

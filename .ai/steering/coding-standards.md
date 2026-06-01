# Coding Standards

**Status**: MANDATORY
**Stack**: TypeScript, React, FastAPI, Modular Monolith, PostgreSQL, Tailwind CSS, TanStack Query, Vite, Vitest, Vercel

---

## File Naming

| Type | Convention | Example |
|------|------------|---------|
| Component | PascalCase | `UserCard.tsx` |
| Hook | use[Feature] | `useAuth.ts` |
| Service | [Feature]Service | `AuthService.ts` |
| Utility | camelCase | `formatDate.ts` |
| Test | *.test.{ts,tsx} | `UserCard.test.tsx` |
| Constant | UPPER_SNAKE | `AUTH_EVENTS.ts` |

---

## TypeScript

```json
// tsconfig.json — strict mode required
{
  "compilerOptions": {
    "strict": true,
    "noImplicitAny": true,
    "strictNullChecks": true,
    "noUncheckedIndexedAccess": true
  }
}
```

- **Never use `any`** — use `unknown` and narrow, or define a proper type
- Prefer `interface` for object shapes, `type` for unions
- Export types with `export type`, not `export`

---

## React Components

```tsx
// Standard component structure
import { type FC } from 'react'

interface Props {
  // define all props with JSDoc
}

export const MyComponent: FC<Props> = ({ prop1, prop2 }) => {
  // 1. Hooks (always first)
  // 2. Handlers
  // 3. Early returns (loading, error, empty)
  // 4. Main render
  return (...)
}
```

Import order:
1. React and react-related
2. Third-party libraries
3. Shared imports (`@/shared/`)
4. Local imports
5. Types (`import type`)
6. Styles (always last)

---

## Tailwind

- Use utility classes directly — avoid `@apply` unless reuse is critical
- Group: layout → spacing → sizing → typography → color → effects
- Extract to component if className exceeds 8 tokens

---

## Testing

- **Coverage target**: ≥ 70% line coverage
- Test user interactions, not implementation details
- Use `describe` blocks: `describe('ComponentName', () => { describe('rendering', ...) })`
- Test loading, error, and empty states


## Performance Targets

| Metric | Target |
|--------|--------|
| Lighthouse | ≥ 90 |
| LCP | < 2.5s |
| CLS | < 0.1 |
| TBT | < 200ms |


## Error Handling

- Always handle async errors explicitly
- Provide user-friendly messages (never expose raw errors)
- Log errors with context before re-throwing

## Git Conventions

```
type(scope): description

Examples:
feat(auth): add OAuth2 login flow
fix(cart): handle null product gracefully
refactor(api): extract request retry logic
```

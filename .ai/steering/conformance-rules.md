# Conformance Rules

**Status**: MANDATORY — these are hard stops, not guidelines

---

## Code Quality

- ❌ No mock data in production code paths
- ❌ No stub implementations (every function must do what it says)
- ❌ No commented-out code committed to main
- ❌ No `console.log` left in production code
- ❌ No hardcoded credentials, API keys, or secrets

## Architecture

- ❌ No circular dependencies
- ❌ No cross-module direct imports (use EventBus or shared layer)
- ❌ No shared mutable global state between modules
- ❌ No business logic in UI components (extract to services/hooks)

## Security

- ❌ No user input rendered without sanitisation
- ❌ No SQL strings built with string concatenation
- ❌ No authentication bypass, even in "test" code paths
- ❌ No sensitive data logged or exposed in error messages
- ❌ No dependencies added without reviewing known CVEs

## Operations

- ❌ No destructive operations without explicit user confirmation
- ❌ No force-push to main/master
- ❌ No skipping pre-commit hooks (--no-verify)
- ❌ No deploying without passing tests

---

## When a Request Would Violate These

1. STOP — don't implement
2. IDENTIFY — which rule applies
3. EXPLAIN — quote the rule
4. PROPOSE — a compliant alternative
5. ASK — confirm before proceeding

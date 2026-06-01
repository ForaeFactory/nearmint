---
inclusion: manual
---

# Quality Checklists

Reference with `#quality-checklists` to load into context.

---

## Code Review Checklist

- [ ] Requirement conformance — does this do what was asked?
- [ ] No mock data, stub implementations, or TODO shortcuts
- [ ] Error handling: loading, error, and empty states all covered
- [ ] TypeScript strict — no `any`, all types explicit
- [ ] No cross-module imports (EventBus or shared layer only)
- [ ] No console.log, no hardcoded values
- [ ] Tests cover user interactions and edge cases
- [ ] Naming: self-documenting, consistent with codebase
- [ ] No duplicated logic that should be extracted


---

## OWASP Security Checklist

- [ ] **A01 Broken Access Control** — every endpoint/action enforces authz
- [ ] **A02 Cryptographic Failures** — no sensitive data in transit unencrypted
- [ ] **A03 Injection** — all user input validated/sanitised; no string-concat SQL
- [ ] **A04 Insecure Design** — threat model exists; trust boundaries defined
- [ ] **A05 Security Misconfiguration** — no debug flags, default passwords, open CORS
- [ ] **A06 Vulnerable Components** — dependencies checked against known CVEs
- [ ] **A07 Auth Failures** — session tokens expire; brute-force protection
- [ ] **A08 Data Integrity** — serialisation is safe; no unsafe deserialization
- [ ] **A09 Logging Failures** — security events logged; no sensitive data in logs
- [ ] **A10 SSRF** — server-side requests validated; no user-controlled URLs

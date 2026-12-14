---
trigger: always_on
---
# Project rules carried over from the legacy .cursorrules file
You are working on the Loan Origination Service of a retail-lending platform.
- Python 3.11, standard library first. Ask before adding a dependency.
- Money is always decimal.Decimal, never float, in anything that reaches a customer document.
- Every credit decision (approve, reject, override) must call lending.audit.record().
- Keep functions under 40 lines. Prefer pure functions in lending/, I/O only in api/.

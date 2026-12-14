# AGENTS.md — Loan Origination Service

## Build and test
- Run unit tests: `python -m unittest discover -s tests -t .`
- Integration tests are slow and noisy: `RUN_INTEGRATION=1 python -m unittest tests.integration.test_ledger_reconciliation`
- Start the API and web calculator: `python -m api.server` (port 8000)

## How to report test results
Never paste full test logs. Report only: failing test name, assertion message, file and line.

## Layout
- `lending/` pure domain logic (EMI, amortization, FOIR eligibility, Murabaha, KYC masking, audit)
- `api/` stdlib HTTP server and `openapi.yaml`
- `web/` customer-portal EMI calculator
- `fixtures/` synthetic application data only, no real customer data

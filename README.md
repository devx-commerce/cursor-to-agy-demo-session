# Loan Origination Service (workshop sample)

A small, realistic lending service with a **heavy Cursor setup**, used to practise migrating to Google Antigravity.
All data is synthetic. Python 3.11+, standard library only (the MCP server needs two packages).

## What's inside
| Path | What it is |
|---|---|
| `lending/` | EMI, amortization, FOIR eligibility, Murabaha, KYC masking, audit trail |
| `api/` | Internal Loan Origination API (`python -m api.server`, port 8000) + `openapi.yaml` |
| `web/calculator.html` | Customer-portal EMI calculator, served at `http://127.0.0.1:8000/calculator` |
| `tools/loan_api_mcp.py` | The API as a read-only MCP server (port 8001) |
| `tests/` | Unit tests. **One fails on purpose** (ticket LOS-1423) |
| `.cursorrules`, `.cursor/`, `lending/.cursor/`, `.cursorignore`, `.cursorindexingignore` | The Cursor setup you will migrate |
| `cursor-user-settings/` | User Rules and Memories to paste into Cursor first (they live in app settings, not files) |
| `MIGRATION_CHECKLIST.md` | 21 items to tick off after migrating |
| `answer-key/` | The expected result. Use it only if you are stuck |

## Before the workshop (10 minutes)
1. Install **Python 3.11+**, **Node.js 20+** (for `npx`), **Google Chrome 144+**, and the **Antigravity App** (latest).
2. Unzip this folder and open it in **Cursor** once. In **Cursor > Settings > Rules > User Rules**, paste the text from `cursor-user-settings/USER_RULES.txt`.
3. Check the code runs: `python -m unittest discover -s tests -t .` should show 15 tests, **1 failure** (that's expected).
4. Optional, for the MCP lab: `python -m pip install -r requirements-dev.txt`

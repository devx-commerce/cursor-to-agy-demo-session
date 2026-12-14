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
| `tools/kyc_vault_mcp.py` | KYC Vault MCP server that needs OAuth sign-in (port 8003) |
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

## OAuth MCP lab (10 minutes)
Shows what an MCP server with OAuth needs before Antigravity can use it. Sign-in is a local demo page: no real accounts, no secrets.

Start it from the repo root: `python tools/kyc_vault_mcp.py` (needs `requirements-dev.txt`). Endpoint: `http://127.0.0.1:8003/mcp`.

1. **Config.** `/migrate-agent-settings` brings `kyc-vault` over from `.cursor/mcp.json` into the `migrated-settings` plugin. Move the entry to `~/.gemini/config/mcp_config.json` (**Settings > Customizations > Open MCP Config**), then refresh. Reference: [Google codelab: Workspace MCP servers with Antigravity](https://codelabs.developers.google.com/google-workspace-mcp-antigravity-ge).
2. **Allowlist.** With a Gemini Enterprise licence, the admin decides which MCP servers run: **Gemini Enterprise > Settings > AI developer tools > Security > Edit > MCP servers**. Paste `admin/ge-mcp-allowlist.json` first: `kyc-vault` shows **Blocked by Admin Policy**. Paste `admin/ge-mcp-allowlist.with-kyc-vault.json` and save: it unblocks.
3. **Sign in.** `kyc-vault` shows **Auth Needed**. App: **Customizations > Installed > MCP Servers > Authenticate**. CLI: `/mcp`, pick `kyc-vault`, **Authenticate**. Sign in on the LOS page, copy the code Antigravity shows and paste it back. Then ask: *"Who am I signed in as on kyc-vault, and what is the KYC status of APP-2026-000184?"*

Restarting `kyc_vault_mcp.py` forgets every sign-in (tokens are kept in memory), so authenticate again after a restart. Reference: [Antigravity MCP docs](https://antigravity.google/docs/mcp/).

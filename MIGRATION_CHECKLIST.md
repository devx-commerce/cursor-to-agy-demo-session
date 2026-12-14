# Cursor → Antigravity migration checklist (21 items)

Tick each row after you check it in Antigravity. "Auto" = `/migrate-agent-settings` does it for you.

| # | Cursor item in this repo | Type | Where it should land in Antigravity | Auto? | Done |
|---|---|---|---|---|---|
| 1 | `.cursor/rules/00-security-baseline.mdc` | Always rule | `.agents/rules/00-security-baseline.md`, `trigger: always_on` | Yes | ☐ |
| 2 | `.cursor/rules/python-service-style.mdc` | Auto Attached (globs) | `.agents/rules/python-service-style.md`, `trigger: glob`, `globs: "**/lending/**/*.py, **/api/**/*.py"` | Yes | ☐ |
| 3 | `.cursor/rules/money-and-rounding.mdc` | Agent Requested (description) | `.agents/rules/money-and-rounding.md`, `trigger: model_decision` + `description` | Yes | ☐ |
| 4 | `.cursor/rules/release-checklist.mdc` | Manual | `.agents/rules/release-checklist.md`, `trigger: manual` (use with @ in the App) | Yes | ☐ |
| 5 | `.cursor/rules/legacy-no-frontmatter.mdc` | No frontmatter | A rule **with** frontmatter. A rule file with no frontmatter is silently ignored by Antigravity | Check | ☐ |
| 6 | `lending/.cursor/rules/islamic-finance.mdc` | Nested rule | Move up to `.agents/rules/islamic-finance.md`, `globs: "**/lending/murabaha.py"` (Antigravity doesn't read nested rule folders) | No | ☐ |
| 7 | `.cursorrules` | Legacy rules file | `.agents/rules/legacy-cursorrules.md` (`always_on`) or paste into `AGENTS.md` | No | ☐ |
| 8 | `AGENTS.md` | Root instructions | Nothing to do. Antigravity reads it natively (always on) | Native | ☐ |
| 9 | Cursor User Rules (Settings) | Personal rules | `~/.gemini/GEMINI.md` | No | ☐ |
| 10 | Cursor Memories | Personal memory | Copy anything important into `AGENTS.md` or a rule | No | ☐ |
| 11 | `.cursor/commands/write-tests.md` | Slash command | Skill `.agents/skills/write-tests/SKILL.md` → `/write-tests` | No | ☐ |
| 12 | `.cursor/commands/review-pr.md` | Slash command | Skill `.agents/skills/review-pr/SKILL.md` → `/review-pr` | No | ☐ |
| 13 | `.cursor/commands/release-notes.md` | Slash command | Skill `.agents/skills/release-notes/SKILL.md` → `/release-notes` | No | ☐ |
| 14 | `.cursor/hooks.json` + `.cursor/hooks/*.py` | Hooks | `.agents/hooks.json` (`PreToolUse` / `PostToolUse`) + scripts rewritten to return `decision` | No | ☐ |
| 15 | `.cursor/mcp.json` → `loan-api` | Remote MCP (`url`) | MCP config with `serverUrl`, `enabledTools` read-only list | Yes | ☐ |
| 16 | `.cursor/mcp.json` → `repo-docs` | Local (stdio) MCP | MCP config, same `command` / `args` | Yes | ☐ |
| 17 | `.cursor/mcp.json` → `github` | Remote MCP + token | Plugin MCP with a `variables` entry for the token. Plugin starts **disabled** until you fill it in | Yes | ☐ |
| 18 | `.cursor/mcp.json` → `los-postgres` | Local MCP + env var | Same as 17 (variable for the DB URL) | Yes | ☐ |
| 19 | `.cursor/mcp.json` → `credit-bureau-sandbox` | **SSE** MCP | Not supported. Move the server to Streamable HTTP or bridge with `npx -y mcp-remote <url>` | No | ☐ |
| 20 | `.cursorignore` / `.cursorindexingignore` | Ignore files | No direct equivalent. Use a `PreToolUse` hook on `read_file` (item 14) or deny rules | No | ☐ |
| 21 | `.cursor/environment.json` | Background-agent setup | Skill `.agents/skills/start-local-stack/SKILL.md` | No | ☐ |

**After migrating MCP, it still won't run until:**
1. Your admin has turned **MCP servers** on and added the server to **Allowed server configuration** (Gemini Enterprise console).
2. The `migrated-settings` plugin is **enabled** in **Customizations > Installed** (it starts disabled if a server needs a token).
3. You approve the first tool call (MCP tools default to **Ask**).

## OAuth MCP lab: `kyc-vault`
`kyc-vault` (`tools/kyc_vault_mcp.py`, port 8003) needs a sign-in before its tools work.

| Step | What to check | Done |
|---|---|---|
| 1 | After `/migrate-agent-settings`, `kyc-vault` is in the plugin's `mcp_config.json`. Move it to `~/.gemini/config/mcp_config.json` (**Settings > Customizations > Open MCP Config**) and refresh | ☐ |
| 2 | Admin allowlist without `kyc-vault` (`admin/ge-mcp-allowlist.json`): it shows **Blocked by Admin Policy**. Paste `admin/ge-mcp-allowlist.with-kyc-vault.json` and save: it unblocks | ☐ |
| 3 | `kyc-vault` shows **Auth Needed**. **Authenticate**, sign in on the LOS page, paste the code back. `whoami` and `get_kyc_status` appear | ☐ |

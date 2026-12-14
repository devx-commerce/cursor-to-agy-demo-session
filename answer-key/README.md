# Answer key: what the repo should look like after a complete migration

Copy `answer-key/.agents/` into the repo root if your own migration got stuck (fallback).
`global/GEMINI.md` goes to `~/.gemini/GEMINI.md` (personal rules, not per repo).

The migration skill also creates a plugin at `~/.gemini/config/plugins/migrated-settings/`
with `plugin.json`, `mcp_config.json` (the MCP servers it found) and, if you let it, `rules/`.

For the OAuth lab, `global/mcp_config.json` shows `kyc-vault` in the central file `~/.gemini/config/mcp_config.json`, where Antigravity loads it.

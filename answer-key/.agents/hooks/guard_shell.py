"""Antigravity PreToolUse hook (matcher run_command): block destructive shell commands.
Ported from .cursor/hooks/guard_shell.py. Antigravity sends camelCase JSON on stdin and expects a
`decision` field back (Cursor used `permission`). We scan the whole payload so we don't depend on
the exact name of the command field."""
import json, sys
payload = sys.stdin.read()
blocked = ["rm -rf", "git push --force", "DROP TABLE", "curl -X DELETE"]
hit = next((b for b in blocked if b in payload), None)
if hit:
    print(json.dumps({"decision": "deny", "reason": f"Blocked by team shell guard: '{hit}' is not allowed."}))
else:
    print(json.dumps({"decision": "allow"}))

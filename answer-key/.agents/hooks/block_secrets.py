"""Antigravity PreToolUse hook (matcher read_file): stop the agent reading secret files.
Ported from .cursor/hooks/block_secrets.py. Also covers what .cursorignore used to do."""
import json, re, sys
payload = sys.stdin.read()
if re.search(r'(\.env(\.[\w-]+)?"|\.pem"|/secrets/|audit\.log\.jsonl)', payload):
    print(json.dumps({"decision": "deny", "reason": "Secret or audit files are off-limits to the agent."}))
else:
    print(json.dumps({"decision": "allow"}))

"""Cursor hook: stop the agent from reading secret files."""
import json, sys
event = json.load(sys.stdin)
path = event.get("file_path", "")
if path.endswith((".env", ".pem")) or "/secrets/" in path or ".env." in path:
    print(json.dumps({"permission": "deny"}))
else:
    print(json.dumps({"permission": "allow"}))

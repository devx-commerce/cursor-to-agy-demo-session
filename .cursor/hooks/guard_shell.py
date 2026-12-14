"""Cursor hook: block destructive shell commands before they run."""
import json, sys
event = json.load(sys.stdin)
cmd = event.get("command", "")
blocked = ["rm -rf", "git push --force", "DROP TABLE", "curl -X DELETE"]
if any(b in cmd for b in blocked):
    print(json.dumps({"permission": "deny", "userMessage": f"Blocked by team policy: {cmd}",
                      "agentMessage": "This command is blocked by the team's shell guard."}))
else:
    print(json.dumps({"permission": "allow"}))

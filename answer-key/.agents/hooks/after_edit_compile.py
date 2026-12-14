"""Antigravity PostToolUse hook: after any tool touches a .py file, byte-compile it to catch syntax errors.
Ported from Cursor's afterFileEdit hook. PostToolUse returns {}."""
import json, re, sys, py_compile, os
payload = sys.stdin.read()
for path in set(re.findall(r'"([^"]+\.py)"', payload)):
    if os.path.isfile(path):
        try:
            py_compile.compile(path, doraise=True)
        except py_compile.PyCompileError as e:
            print(str(e), file=sys.stderr)
print("{}")

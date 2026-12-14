"""Cursor hook: after the agent edits a Python file, byte-compile it to catch syntax errors early."""
import json, sys, py_compile
event = json.load(sys.stdin)
path = event.get("file_path", "")
if path.endswith(".py"):
    try:
        py_compile.compile(path, doraise=True)
    except py_compile.PyCompileError as e:
        print(str(e), file=sys.stderr)

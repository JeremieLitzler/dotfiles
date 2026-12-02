"""PreToolUse hook (Bash): refuse git commit/push and shell file writes in a repo on main/master.

Exit 2 blocks the call and feeds stderr back to Claude. Anything unexpected lets it through.
"""
import json
import os
import re
import subprocess
import sys

try:
    data = json.load(sys.stdin)
    cmd = (data.get("tool_input") or {}).get("command") or ""
    cwd = data.get("cwd") or "."
except Exception:
    sys.exit(0)

def target_dir(command, default):
    """The repo the command works in: a `cd <dir>` or `git -C <dir>` beats the session's cwd."""
    m = re.search(r"(?:^|[;&|]\s*|&&\s*)(?:cd\s+|(?:rtk\s+)?git\s+-C\s+)(\"[^\"]+\"|'[^']+'|\S+)", command)
    if not m:
        return default
    path = os.path.expanduser(m.group(1).strip("\"'"))
    drive = re.match(r"^/([a-zA-Z])/(.*)", path)  # Git Bash path on Windows
    if drive:
        path = f"{drive.group(1)}:/{drive.group(2)}"
    return path if os.path.isdir(path) else default


cwd = target_dir(cmd, cwd)
# Heredoc bodies and quoted strings are text, not shell operators (a "> " blockquote in a gh comment).
# The heredoc line itself (cat > file <<EOF) stays, so the write is still seen.
cmd = re.sub(r"<<-?\s*(['\"]?)(\w+)\1[^\n]*\n.*?\n\s*\2\b", "", cmd, flags=re.S)
cmd = re.sub(r'"(?:\\.|[^"\\])*"|\'[^\']*\'', '""', cmd)
cmd = re.sub(r"\d?>>?\s*(/dev/null|&\d)", "", cmd)  # harmless redirects
# git commit / push (with or without the rtk prefix, in chains), redirections, sed -i, tee.
risky = re.search(
    r"(^|[;&|]\s*|&&\s*)(rtk\s+)?git\s+(-C\s+\S+\s+)?(commit|push)\b"
    r"|(^|[^>])>>?\s*[^\s&|>]|\bsed\s+(-\w*i|--in-place)|\btee\b",
    cmd,
)
if not risky:
    sys.exit(0)
try:
    branch = subprocess.run(
        ["git", "-C", cwd, "rev-parse", "--abbrev-ref", "HEAD"],
        capture_output=True, text=True, timeout=5,
    )
except Exception:
    sys.exit(0)

name = branch.stdout.strip()
if branch.returncode == 0 and name in ("main", "master"):
    print(
        f"Blocked: this command commits, pushes or writes files while the repo is on '{name}'. "
        f"Create a feature branch first: git checkout -b <type>/<issue>-<slug>.",
        file=sys.stderr,
    )
    sys.exit(2)
sys.exit(0)

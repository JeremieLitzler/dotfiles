#!/usr/bin/env python3
"""Print the N newest screenshots (absolute paths, newest first), one per line.
Order = filename descending (names embed YYYY-MM-DD HHMMSS), so it is deterministic
and independent of file mtimes. Usage: latest.py [N=1] [FOLDER]"""
import sys
from pathlib import Path

n = int(sys.argv[1]) if len(sys.argv) > 1 else 1
folder = Path(sys.argv[2] if len(sys.argv) > 2 else r"E:\Pictures\Screenshots")
if not folder.is_dir():
    sys.exit(f"Folder not found: {folder}")
files = sorted(folder.glob("*.png"), key=lambda p: p.name, reverse=True)
for p in files[:n]:
    print(p)

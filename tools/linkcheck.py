#!/usr/bin/env python3
"""Check that every internal href/src in the built site points to an existing file.  python3 tools/linkcheck.py [dir]"""
import os
import re
import sys
import urllib.parse

root = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(__file__), ".."))
bad = []
for dp, dn, fn in os.walk(root):
    dn[:] = [d for d in dn if not d.startswith(".") and d not in ("tools", "content", "__pycache__")]
    for f in fn:
        if not f.endswith(".html"):
            continue
        html = open(os.path.join(dp, f), encoding="utf-8").read()
        for u in re.findall(r'(?:href|src)="(/[^"#]*)', html):
            if u.startswith("//"):
                continue
            path = urllib.parse.unquote(u.split("?")[0])
            target = os.path.join(root, path.lstrip("/"))
            if path.endswith("/"):
                target = os.path.join(target, "index.html")
            if not os.path.exists(target):
                bad.append((os.path.relpath(os.path.join(dp, f), root), u))
for page, u in bad[:40]:
    print("broken:", page, "->", u)
print("links ok" if not bad else f"{len(bad)} broken links")
sys.exit(1 if bad else 0)

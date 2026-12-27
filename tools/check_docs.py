#!/usr/bin/env python3
"""Simple docs check: required files exist and relative markdown links point to real files."""
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REQUIRED = ["README.md", "docs/DESIGN.md", "ROADMAP.md", "AGENTS.md", ".gitignore"]
LINK_RE = re.compile(r"\]\(([^)\s]+)\)")


def main():
    errors = []
    for rel in REQUIRED:
        if not os.path.isfile(os.path.join(ROOT, rel)):
            errors.append(f"missing required file: {rel}")
    checked = 0
    for base, dirs, files in os.walk(ROOT):
        dirs[:] = [d for d in dirs if d != ".git"]
        for fn in files:
            if not fn.endswith(".md"):
                continue
            path = os.path.join(base, fn)
            with open(path, encoding="utf-8") as f:
                text = f.read()
            for target in LINK_RE.findall(text):
                if re.match(r"^[a-z]+:", target) or target.startswith("#"):
                    continue
                target = target.split("#", 1)[0]
                checked += 1
                if not os.path.exists(os.path.normpath(os.path.join(base, target))):
                    errors.append(f"{os.path.relpath(path, ROOT)}: broken link {target}")
    for e in errors:
        print(e)
    if errors:
        print(f"Docs check failed: {len(errors)} error(s).")
        return 1
    print(f"Docs check passed: {len(REQUIRED)} required file(s), {checked} relative link(s).")
    return 0


if __name__ == "__main__":
    sys.exit(main())

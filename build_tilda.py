#!/usr/bin/env python3
"""Сборка T123-версии лендинга: подменяет assets/<file> на абсолютные URL.

Использование:
  python3 build_tilda.py asset_urls.json > tilda_embed.html

asset_urls.json: {"aleksei.jpg": "https://static.tildacdn.com/.../aleksei.jpg", ...}
Файлы, которых нет в маппинге, оставляются как есть (скрипт ругается в stderr).
"""
import json, re, sys, pathlib

here = pathlib.Path(__file__).parent
html = (here / "index.html").read_text(encoding="utf-8")
mapping = json.loads(pathlib.Path(sys.argv[1]).read_text(encoding="utf-8"))

missing = set()

def sub(m):
    name = m.group(1)
    if name in mapping:
        return mapping[name]
    missing.add(name)
    return m.group(0)

out = re.sub(r"assets/([A-Za-z0-9_.\-]+)", sub, html)

used = set(re.findall(r"assets/([A-Za-z0-9_.\-]+)", html))
for name in sorted(missing):
    print(f"!! нет URL для: {name}", file=sys.stderr)
for name in sorted(set(mapping) - used):
    print(f"-- в маппинге, но не используется: {name}", file=sys.stderr)

sys.stdout.write(out)

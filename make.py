#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""links.json -> <path>/index.html redirect pages for raraclass.github.io.

Usage: python3 make.py   (then commit and push; GitHub Pages serves it in 1-2 min)
"""
import html
import json
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent
LINKS = json.loads((ROOT / "links.json").read_text(encoding="utf-8"))

TPL = """<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex">
<title>{title}</title>
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta http-equiv="refresh" content="0; url={to_attr}">
<script>location.replace({to_js});</script>
</head>
<body style="font-family:sans-serif;text-align:center;padding:40px 16px">
<p><a href="{to_attr}">{title} 페이지로 이동해요</a></p>
</body>
</html>
"""

for path, v in LINKS.items():
    folder = ROOT / path if path else ROOT
    folder.mkdir(parents=True, exist_ok=True)
    page = TPL.format(
        title=html.escape(v["title"]),
        desc=html.escape(v.get("desc", "")),
        to_attr=html.escape(v["to"], quote=True),
        to_js=json.dumps(v["to"]),
    )
    (folder / "index.html").write_text(page, encoding="utf-8")
    print(f"/{path} -> {v['to'][:90]}")

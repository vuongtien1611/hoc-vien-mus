# -*- coding: utf-8 -*-
"""Sinh toàn bộ trang HTML tĩnh.  Chạy:  python tools/build.py
Website KHÔNG cần build để chạy; script chỉ dùng khi muốn sửa header/footer/dữ liệu đồng loạt."""
import importlib
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.dont_write_bytecode = True

import config as C  # noqa: E402
from ui import ROOT  # noqa: E402

MODULES = ["page_home", "page_courses", "page_brand", "page_content"]


def main():
    pages = {}
    for name in MODULES:
        if not (Path(__file__).parent / f"{name}.py").exists():
            continue
        pages.update(importlib.import_module(name).build())
    for filename, html in pages.items():
        (ROOT / filename).write_text(html, encoding="utf-8", newline="\n")

    base = C.SITE_URL or C.SITEMAP_FALLBACK
    skip = {"404.html", "search.html"}
    urls = "\n".join(f"  <url><loc>{base}{'' if f == 'index.html' else f}</loc></url>" for f in pages if f not in skip)
    (ROOT / "sitemap.xml").write_text(f'<?xml version="1.0" encoding="UTF-8"?>\n<!-- Domain cần xác nhận trước khi triển khai: sửa SITE_URL trong tools/config.py -->\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{urls}\n</urlset>\n', encoding="utf-8")
    (ROOT / "robots.txt").write_text(f"# Với môi trường demo/staging, đổi thành 'Disallow: /'\nUser-agent: *\nAllow: /\n\nSitemap: {base}sitemap.xml\n", encoding="utf-8")
    print(f"{len(pages)} trang:", ", ".join(pages))


if __name__ == "__main__":
    main()

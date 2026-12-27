#!/usr/bin/env python3
"""サイトマップの URL を IndexNow（Bing など）へ知らせる。公開したあとに実行する。

    python3 tools/indexnow.py

鍵はリポジトリ直下の 32 桁の .txt（公開してよい所有確認用のファイル）。
"""
import json, re, urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
HOST = "rent.pavilitas.co.jp"
key = next(p.stem for p in ROOT.glob("*.txt") if re.fullmatch(r"[0-9a-f]{32}", p.stem))
urls = re.findall(r"<loc>(.*?)</loc>", (ROOT / "sitemap.xml").read_text())
req = urllib.request.Request("https://api.indexnow.org/indexnow", json.dumps({"host": HOST, "key": key, "keyLocation": f"https://{HOST}/{key}.txt", "urlList": urls}).encode(), {"Content-Type": "application/json; charset=utf-8"})
with urllib.request.urlopen(req, timeout=30) as r:
    print(r.status, len(urls), "URLs")

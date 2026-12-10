"""Collect public story metadata and publish a static analytics snapshot."""
import argparse
import csv
import io
import json
import re
import time
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import urlsplit
from urllib.request import Request, urlopen
from concurrent.futures import ThreadPoolExecutor

ROOT = Path(__file__).resolve().parents[1]
API = 'https://hacker-news.firebaseio.com/v0/'
FIELDS = ['id', 'title', 'domain', 'score', 'comments', 'published', 'discussion']

def fetch(url):
    for attempt in range(3):
        try:
            with urlopen(Request(url, headers={'User-Agent': 'IndependentHNAnalytics/1.0'}), timeout=15) as response:
                return response.read()
        except OSError:
            if attempt == 2: raise
            time.sleep(2 ** attempt)

def normalize(item):
    if not isinstance(item, dict) or item.get('type') != 'story' or item.get('dead') or item.get('deleted'): return None
    ident = item.get('id')
    title = item.get('title')
    if type(ident) is not int or ident <= 0 or not isinstance(title, str) or not title.strip(): return None
    def number(key):
        value = item.get(key)
        return value if type(value) is int and value >= 0 else None
    try:
        url = urlsplit(item.get('url') or '')
        domain = url.hostname if url.scheme in ('http','https') else None
    except ValueError: domain = None
    stamp = number('time')
    try: published = datetime.fromtimestamp(stamp, timezone.utc).isoformat() if stamp is not None else None
    except (OverflowError, OSError, ValueError): published = None
    return dict(id=ident, title=title.strip(), domain=domain or 'news.ycombinator.com', score=number('score'), comments=number('descendants'), published=published, discussion=f'https://news.ycombinator.com/item?id={ident}')

def collect_api(limit):
    ids = json.loads(fetch(API + 'topstories.json'))[:limit]
    with ThreadPoolExecutor(max_workers=4) as pool:
        items = list(pool.map(lambda ident: json.loads(fetch(API + f'item/{int(ident)}.json')), ids))
    return [row for item in items if (row := normalize(item))]

def collect_html(pages):
    from bs4 import BeautifulSoup
    rows = []
    for page in range(1, pages + 1):
        soup = BeautifulSoup(fetch(f'https://news.ycombinator.com/news?p={page}'), 'html.parser')
        for tr in soup.select('tr.athing'):
            link = tr.select_one('.titleline > a')
            if not link or not str(tr.get('id','')).isdigit(): continue
            sub = tr.find_next_sibling('tr')
            score = sub.select_one('.score') if sub else None
            comments = None
            for a in sub.select('a') if sub else []:
                match = re.fullmatch(r'(\d+)\s+comments?', a.get_text(strip=True))
                if match: comments = int(match[1])
                elif a.get_text(strip=True) == 'discuss': comments = 0
            pts = re.search(r'\d+', score.get_text()) if score else None
            row = normalize(dict(type='story',id=int(tr['id']),title=link.get_text(strip=True),url=link.get('href'),score=int(pts[0]) if pts else None,descendants=comments))
            if row: rows.append(row)
        time.sleep(1)
    return rows

def unique(rows):
    return list({r['id']:r for r in rows}.values())

def safe_cell(value):
    return "'" + value if isinstance(value,str) and value.lstrip().startswith(('=','+','-','@','\t','\r')) else value

def publish(rows, source, target):
    rows = unique(rows)
    if not rows: raise ValueError('Empty collection: existing snapshot preserved')
    target.mkdir(parents=True, exist_ok=True)
    payload = dict(source=source, refreshed=datetime.now(timezone.utc).isoformat(), stories=rows)
    buffer = io.StringIO()
    writer = csv.DictWriter(buffer, fieldnames=FIELDS)
    writer.writeheader(); writer.writerows({k:safe_cell(v) for k,v in r.items()} for r in rows)
    from openpyxl import Workbook
    book = Workbook(); sheet = book.active; sheet.title = 'Stories'; sheet.append(FIELDS)
    for row in rows: sheet.append([safe_cell(row[k]) for k in FIELDS])
    book.save(target/'stories.tmp.xlsx')
    (target/'stories.tmp.json').write_text(json.dumps(payload, ensure_ascii=False),encoding='utf-8')
    (target/'stories.tmp.csv').write_text(buffer.getvalue(),encoding='utf-8')
    for ext in ('xlsx','csv','json'): (target/f'stories.tmp.{ext}').replace(target/f'stories.{ext}')

if __name__ == '__main__':
    parser = argparse.ArgumentParser(); parser.add_argument('--source', choices=['api','html'],default='api'); parser.add_argument('--limit',type=int,default=60); parser.add_argument('--pages',type=int,default=2)
    args = parser.parse_args()
    if not 1 <= args.limit <= 200 or not 1 <= args.pages <= 5: parser.error('limit 1–200; pages 1–5')
    rows = collect_api(args.limit) if args.source == 'api' else collect_html(args.pages)
    publish(rows,args.source,ROOT/'docs/data'); print(f'Published {len(unique(rows))} stories')

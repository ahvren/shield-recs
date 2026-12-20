"""Verify a curated Shield feed and stage a consistent feed/feedback pair. No Git writes."""
import argparse
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime
import json
from pathlib import Path
import re
import time
from urllib.parse import urlparse
from zoneinfo import ZoneInfo

from jwlib import MINE, subscription_links
from jwq import q
from seen import EVENTS, ROOT, seen, state

HOSTS = {
    'Netflix': 'netflix.com', 'Prime Video': 'amazon.com', 'HBO Max': 'hbomax.com',
    'Disney+': 'disneyplus.com', 'Hulu': 'hulu.com', 'HIDIVE': 'hidive.com',
    'Crunchyroll': 'crunchyroll.com',
}
# This JustWatch record sometimes supplies a different numeric ID. Match all
# remaining identifiers and preserve the original movie ID used by the Shield.
KNOWN_IDS = {('movie', 'tt0209144', 2000, '/us/movie/memento'): 77}


def match(item, node):
    c = node['content']
    ids = c.get('externalIds') or {}
    identity = (item['type'], item['imdb'], item['year'], c['fullPath'])
    return (node['objectType'].lower() == item['type']
            and ids.get('imdbId') == item['imdb']
            and c['originalReleaseYear'] == item['year']
            and (str(ids.get('tmdbId')) == str(item['tmdb'])
                 or KNOWN_IDS.get(identity) == item['tmdb']))


def lookup(item):
    title = item['title']
    slug = item['justwatch'].rstrip('/').split('/')[-1].replace('-', ' ')
    error = 'no exact match'
    for query in dict.fromkeys([title, f"{title} {item['year']}", slug]):
        for attempt in range(3):
            try:
                data = q(query)
                if data.get('errors'):
                    raise ValueError('JustWatch returned errors')
                edges = data['data']['popularTitles']['edges']
                break
            except (OSError, ValueError, KeyError, TypeError) as exc:
                if attempt == 2:
                    return title, None, str(exc)
                time.sleep(2 ** attempt)
        for edge in edges:
            node = edge['node']
            if not match(item, node):
                continue
            links = subscription_links(node)
            if not links:
                error = 'no included US subscription'
                continue
            url = 'https://www.justwatch.com' + node['content']['fullPath']
            return title, (url, links), None
    return title, None, error


def check_link(service, url):
    parts = urlparse(url)
    domain = HOSTS[service]
    host = parts.hostname or ''
    if (parts.scheme != 'https' or not (host == domain or host.endswith('.' + domain))
            or not parts.path.strip('/') or re.match(r'^/(?!us/)[a-z]{2}/[a-z]{2}/', parts.path)):
        raise ValueError(f'Check service URL for {service} at {url}')


def validate(feed, poster_paths, returns):
    items, keys, imdbs, images = [], set(), set(), set()
    if feed['region'] != 'US' or set(feed['services']) != set(MINE.values()):
        raise ValueError('Unexpected region or service configuration')
    rows = feed['rows'] + [feed['anime']]
    if [r['label'] for r in rows] != ['Movies', 'Shows', 'Anime']:
        raise ValueError('Expected Movies and Shows plus the separate Anime row')
    for row in rows:
        if len(row['items']) != 50:
            raise ValueError(f"{row['label']} needs 50 items")
        for item in row['items']:
            typ = 'movie' if row['label'] == 'Movies' else 'show'
            title, year = item['title'], item['year']
            imdb, key = item['imdb'], (typ, item['tmdb'])
            path = item['poster']
            if (item['type'] != typ or not isinstance(key[1], int) or key[1] <= 0
                    or not isinstance(year, int) or not re.fullmatch(r'tt[0-9]+', imdb or '')
                    or not item['genres'] or not all(item[x].strip() for x in ('title', 'why', 'synopsis'))
                    or not item['justwatch'].startswith('https://www.justwatch.com/us/')):
                raise ValueError(f'Incomplete metadata for {title}')
            if key in keys or imdb in imdbs or path in images:
                raise ValueError(f'Duplicate ID or poster for {title}')
            keys.add(key)
            imdbs.add(imdb)
            images.add(path)
            if not re.fullmatch(r'posters/[-a-zA-Z0-9_.]+[.]jpg', path) or path not in poster_paths:
                raise ValueError(f'Missing poster for {title} at {path}')
            earlier = seen(title, key[1], typ, year)
            if earlier and not (typ == 'show' and imdb in returns and earlier.get('action') != 'decline'):
                raise ValueError(f'Already watched, rated or declined: {title}')
            items.append(item)
    return items


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('draft', nargs='?', type=Path, default=ROOT / 'recs.json')
    ap.add_argument('--tree', type=Path, help='GitHub tree JSON for unchanged posters in a sparse checkout')
    ap.add_argument('--returning', action='append', default=[], help='IMDb ID of a verified returning series')
    ap.add_argument('--stage', type=Path, help='Write verified files to a separate scratch directory')
    ap.add_argument('--full', action='store_true', help='Label a completed editorial re-ranking as a full rebuild')
    args = ap.parse_args()
    current = json.loads((ROOT / 'recs.json').read_text(encoding='utf-8'))
    feed = json.loads(args.draft.read_text(encoding='utf-8'))
    if feed['services'] != current['services'] or feed['schema'] != current['schema']:
        raise ValueError('Preserve the existing client schema and packages')
    done = set(state['processed_ids'])
    pending = [e for e in EVENTS if e['id'] not in done]
    for e in pending:
        print('Pending', e['action'], e.get('title', e.get('undoes')), e.get('rating', ''))
    inventory = set()
    if args.tree:
        tree = json.loads(args.tree.read_text(encoding='utf-8'))
        if isinstance(tree, dict):
            if tree.get('truncated'):
                raise ValueError('GitHub tree is incomplete')
            tree = tree['tree']
        inventory.update(e['path'] for e in tree if e['type'] == 'blob' and e.get('size', 0) > 5000)
    for path in (ROOT / 'posters').glob('*.jpg'):
        data = path.read_bytes()
        if len(data) < 5000 or not data.startswith(b'\xff\xd8\xff') or b'\xff\xd9' not in data[-32:]:
            raise ValueError(f'Invalid JPEG at {path}')
        inventory.add('posters/' + path.name)
    items = validate(feed, inventory, set(args.returning))
    errors = []
    with ThreadPoolExecutor(max_workers=4) as pool:
        for item, (title, result, error) in zip(items, pool.map(lookup, items)):
            if error:
                errors.append(f'{title}: {error}')
                continue
            url, links = result
            for service, link in links.items():
                check_link(service, link)
            if links != item['links']:
                print('Updated offers', title, list(links))
            # Preserve the preferred app when the provider response changes order.
            order = list(dict.fromkeys([s for s in item['services'] if s in links] + list(links)))
            item.update(services=order, links={s: links[s] for s in order}, justwatch=url)
    if errors:
        raise SystemExit('\n'.join(errors))
    print('Verified', len(items), 'items and', sum(len(x['links']) for x in items), 'US subscription links')
    if not args.stage:
        return
    if args.stage.resolve() == ROOT.resolve():
        raise SystemExit('Use a separate staging directory')
    if not args.full and not pending and feed == current:
        print('No changes')
        return
    now = datetime.now(ZoneInfo('America/Phoenix'))
    feed['generated'] = now.isoformat(timespec='minutes')
    feed['availability_source'] = f'JustWatch US, subscription (FLATRATE) offers only. All three rows checked {now.date()}.'
    mode = 'Full rebuild' if args.full else 'Daily update'
    feed['availability_note'] = mode + ' using the latest Shield feedback and manual ratings. All 150 picks checked against the seven configured US services. Availability by season can vary.'
    processed = dict(state, processed_ids=state['processed_ids'] + [e['id'] for e in pending])
    (args.stage / 'feedback').mkdir(parents=True, exist_ok=True)
    for dest, obj in (('recs.json', feed), ('feedback/processed.json', processed)):
        (args.stage / dest).write_text(json.dumps(obj, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')


if __name__ == '__main__':
    main()

#!/usr/bin/env python3
"""JustWatch metadata, US subscription offers and poster helpers."""
import json, os, re, time, urllib.request, urllib.parse, datetime, hashlib

from jwq import q

R = os.environ.get('SHIELD_REPO','/workspace/shield-recs/')
MINE = {
    'Netflix': 'Netflix',
    'Amazon Prime Video': 'Prime Video',
    'HBO Max': 'HBO Max',
    'Disney Plus': 'Disney+',
    'Crunchyroll': 'Crunchyroll',
    'Hulu': 'Hulu',
    'HiDive': 'HIDIVE',
}
GEN = {
    'act': 'Action', 'ani': 'Animation', 'cmy': 'Comedy', 'crm': 'Crime',
    'doc': 'Documentary', 'drm': 'Drama', 'eur': 'European', 'fml': 'Family',
    'fnt': 'Fantasy', 'hrr': 'Horror', 'hst': 'History', 'msc': 'Music',
    'rma': 'Romance', 'scf': 'Sci-Fi', 'spt': 'Sport', 'trl': 'Thriller',
    'war': 'War', 'wsn': 'Western', 'rly': 'Reality',
}

def unwrap(u):
    if u and 'pxf.io' in u:
        try:
            return urllib.parse.parse_qs(urllib.parse.urlparse(u).query)['u'][0]
        except Exception:
            return u
    return u

def subscription_links(node):
    """Keep only base US subscriptions. Discard separately billed channels."""
    links = {}
    for offer in node['offers']:
        if offer['monetizationType'] != 'FLATRATE':
            continue
        service = MINE.get(offer['package']['clearName'])
        url = unwrap(offer.get('standardWebURL'))
        if not service or not url or not url.startswith('https://'):
            continue
        # Some US Max results point to the Australian copy of the same show.
        # Use the region-neutral show URL, preserving the title's UUID.
        if service == 'HBO Max':
            url = re.sub(r'^https://www[.]hbomax[.]com/au/en/show/([0-9a-f-]{36})(?:[?].*)?$',
                         r'https://www.hbomax.com/show/\1', url)
        links.setdefault(service, url)
    return links


def jw_find(title, year, typ, retries=4):
    """typ: movie|show. Only subscription offers on MINE services."""
    want = 'MOVIE' if typ == 'movie' else 'SHOW'
    last = None
    for attempt in range(retries):
        try:
            res = q(title)
            break
        except Exception as ex:
            last = ex
            time.sleep(2 + attempt)
    else:
        print('JW ERR', title, last)
        return None
    for e in res['data']['popularTitles']['edges']:
        n = e['node']
        c = n['content']
        if n['objectType'] != want:
            continue
        y = c.get('originalReleaseYear') or 0
        if year and abs(y - year) > 1:
            continue
        seen = subscription_links(n)
        ext = c.get('externalIds') or {}
        if not seen or not ext.get('imdbId') or not ext.get('tmdbId') or not c.get('posterUrl'):
            continue
        return {
            'title': c['title'],
            'year': c['originalReleaseYear'],
            'type': typ,
            'services': list(seen),
            'links': seen,
            'synopsis': (c.get('shortDescription') or '').strip(),
            'genres': [GEN.get(g['shortName'], g['shortName']) for g in (c.get('genres') or [])],
            'imdb': ext['imdbId'],
            'tmdb': str(ext['tmdbId']),
            'justwatch': 'https://www.justwatch.com' + c['fullPath'],
            'posterUrl': c['posterUrl'],
            'fullPath': c['fullPath'],
            'slug': c['fullPath'].rstrip('/').split('/')[-1],
        }
    return None

def download_poster(item, prefix):
    slug = item.get('slug') or re.sub(r'[^a-z0-9]+', '-', item['title'].lower()).strip('-')
    fn = f'posters/{prefix}-{slug}.jpg'
    path = R + fn
    if os.path.exists(path) and os.path.getsize(path) > 5000:
        item['poster'] = fn
        return fn
    pu = 'https://images.justwatch.com' + item['posterUrl'].replace('{profile}', 's592').replace('{format}', 'jpg')
    for attempt in range(3):
        try:
            data = urllib.request.urlopen(
                urllib.request.Request(pu, headers={'User-Agent': 'Mozilla/5.0'}), timeout=30
            ).read()
            assert data[:3] == b'\xff\xd8\xff' and len(data) > 5000
            open(path, 'wb').write(data)
            item['poster'] = fn
            return fn
        except Exception as ex:
            time.sleep(1 + attempt)
            err = ex
    raise RuntimeError(f'poster fail {item["title"]}: {err}')


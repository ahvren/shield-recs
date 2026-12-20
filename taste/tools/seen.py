"""Look up prior feedback. For a precise match pass title, TMDB ID, type and year."""
import json
import os
from pathlib import Path
import re
import sys
import unicodedata

TASTE = Path(__file__).resolve().parents[1]
ROOT = TASTE.parent
sys.path.insert(0, str(TASTE))
from data import ROWS


def norm(text):
    text = unicodedata.normalize('NFKD', text.casefold()).encode('ascii', 'ignore').decode()
    return re.sub(r'[^a-z0-9]', '', re.sub(r'\[.*?\]|\(.*?\)', '', text))


def read_events(path):
    return [json.loads(line) for line in Path(path).read_text(encoding='utf-8').splitlines()
            if line.strip()]


def history(events, ignored):
    """Deduplicate before replay. An undo can reinstate a previous rating."""
    by_id = {}
    for event in events:
        key = event['id']
        if key in ignored or event.get('test'):
            continue
        if key in by_id and by_id[key] != event:
            raise ValueError(f'Conflicting copies of event {key}')
        by_id[key] = event
    cancelled, active = set(), []
    for event in reversed(list(by_id.values())):
        if event['id'] in cancelled:
            continue
        if event['action'] == 'undo':
            cancelled.add(event['undoes'])
        elif event['action'] in ('rate', 'watched', 'decline'):
            active.append(event)
        else:
            raise ValueError(f"Unrecognized action for event {event['id']}")
    return list(by_id.values()), list(reversed(active))


state = json.loads((ROOT / 'feedback/processed.json').read_text(encoding='utf-8'))
events = read_events(ROOT / 'feedback/feedback.jsonl')
pending = os.environ.get('SHIELD_PENDING')
if pending and Path(pending).is_file():
    events += read_events(pending)
EVENTS, FB = history(events, set(state.get('ignored_test_events', [])))


def seen(t, tmdb=None, typ=None, year=None):
    """Legacy one/two-argument calls work. Pass typ to separate films and TV."""
    name = norm(t)
    typ = typ.lower() if typ else None
    for event in reversed(FB):
        if typ and event.get('type', '').lower() != typ:
            continue
        if tmdb and event.get('tmdb'):
            if str(tmdb) == str(event['tmdb']):
                return event
        elif name and norm(event['title']) == name:
            return event
    for row in reversed(ROWS):
        kind = 'movie' if row['medium'] in ('movie', 'anime_movie', 'anim_movie') else 'show'
        if (typ and typ != kind) or row['hi'] < 0:
            continue
        if year and row.get('year') and abs(int(year) - int(row['year'])) > 1:
            continue
        if name and norm(row['title']) == name:
            return row
    return None


if __name__ == '__main__':
    for title in sys.argv[1:]:
        print(title, '=>', seen(title))

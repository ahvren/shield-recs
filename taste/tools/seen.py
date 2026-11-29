"""Seen/rated lookup for rebuilds. Repo-relative: reads taste/data.py and feedback/feedback.jsonl.
Usage: python3 taste/tools/seen.py "Title" ...   (prints the rating record if seen, else None)
Optional: set SHIELD_PENDING=/path/to/pending.jsonl to include ratings that have not landed in feedback.jsonl yet."""
import json,re,sys,os,unicodedata
HERE=os.path.dirname(os.path.abspath(__file__)); TASTE=os.path.dirname(HERE); R=os.path.dirname(TASTE)+'/'
sys.path.insert(0,TASTE)
from data import ROWS
def norm(t): return re.sub(r'[^a-z0-9]','',re.sub(r'\[.*?\]|\(.*?\)','',unicodedata.normalize('NFKD',t.lower()).encode('ascii','ignore').decode()))
SEEN={norm(r['title']):r for r in ROWS}
FB=[json.loads(l) for l in open(R+'feedback/feedback.jsonl') if l.strip()]
P=os.environ.get('SHIELD_PENDING')
if P and os.path.exists(P): FB+=[json.loads(l) for l in open(P) if l.strip()]
FBT={}
for e in FB:
    if e.get('test'): continue
    FBT[norm(e['title'])]=e; FBT[str(e['tmdb'])]=e
def seen(t,tmdb=None):
    n=norm(t)
    # Shield feedback (newest, latest rating wins) takes precedence over the manual data.py history
    return FBT.get(n) or (FBT.get(str(tmdb)) if tmdb else None) or SEEN.get(n)
if __name__=='__main__':
    for t in sys.argv[1:]: print(t,'=>',seen(t))

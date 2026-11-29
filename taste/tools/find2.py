import sys,json,os,time,re
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','tools'))
import jwlib
from jwq import q
from seen import seen
from concurrent.futures import ThreadPoolExecutor
WORK=os.environ.get('SHIELD_WORK','/workspace/shield-work'); os.makedirs(WORK,exist_ok=True); C=WORK+'/cache.json'
if not os.path.exists(C): json.dump({},open(C,'w'))
def nz(t): return re.sub(r'[^a-z0-9]','',t.lower())
def find2(title,year,typ):
    want='MOVIE' if typ=='movie' else 'SHOW'
    best=None
    for qs in [f"{title} {year}" if year else title, title]:
        res=None
        for k in range(4):
            try: res=q(qs); break
            except Exception: time.sleep(2+k)
        if not res: continue
        for e in res['data']['popularTitles']['edges']:
            n=e['node'];c=n['content']
            if n['objectType']!=want: continue
            y=c.get('originalReleaseYear') or 0
            if year and abs(y-year)>1: continue
            if nz(title)[:6] not in nz(c['title']) and nz(c['title'])[:6] not in nz(title) : continue
            seen_={}
            for pref in ('FLATRATE','FREE','ADS'):
                for o in n['offers']:
                    if o['monetizationType']!=pref: continue
                    s=jwlib.MINE.get(o['package']['clearName'])
                    if s and s not in seen_: seen_[s]=jwlib.unwrap(o['standardWebURL'])
            ext=c.get('externalIds') or {}
            if not seen_ or not ext.get('imdbId') or not ext.get('tmdbId') or not c.get('posterUrl'): continue
            return {'title':c['title'],'year':c['originalReleaseYear'],'type':typ,'services':list(seen_),'links':seen_,'synopsis':(c.get('shortDescription') or '').strip(),'genres':[jwlib.GEN.get(g['shortName'],g['shortName']) for g in (c.get('genres') or [])],'imdb':ext['imdbId'],'tmdb':str(ext['tmdbId']),'justwatch':'https://www.justwatch.com'+c['fullPath'],'posterUrl':c['posterUrl'],'fullPath':c['fullPath'],'slug':c['fullPath'].rstrip('/').split('/')[-1]}
    return None
if __name__=='__main__':
    typ=sys.argv[1]; items=sys.argv[2:]
    cache=json.load(open(C))
    todo=[]
    for t in items:
        yr=None
        if '@' in t: t,yr=t.split('@'); yr=int(yr)
        k=f"{typ}|{t}|{yr}"
        if cache.get(k): continue
        todo.append((t,yr,k))
    with ThreadPoolExecutor(5) as ex:
        res=list(ex.map(lambda a:find2(a[0],a[1],typ),todo))
    for (t,yr,k),h in zip(todo,res): cache[k]=h
    json.dump(cache,open(C,'w'))
    for t in items:
        yr=None
        if '@' in t: t,yr=t.split('@'); yr=int(yr)
        h=cache.get(f"{typ}|{t}|{yr}")
        if not h: print('XX  ',t); continue
        s=seen(h['title'],h['tmdb'])
        print(('SEEN ' if s else 'ok   ')+f"{h['title']} ({h['year']}) {h['services']} {h['genres']} tmdb={h['tmdb']}")

import json,os,sys,re,datetime
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','tools')); os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','tools'))
import jwlib
from seen import seen
from lists import MOV,SHO
R=os.environ.get('SHIELD_REPO','/workspace/shield-recs/')
old=json.load(open(R+'recs.json'))
curall={int(i['tmdb']) for r in old['rows'] for i in r['items']}
cache=json.load(open('/workspace/wk1128/cache.json'))
B={}
for typ in ('MOVIE','SHOW'):
    for x in json.load(open(f'/workspace/wk1128/browse_{typ}.json')): B[(typ,x['title'].lower(),x['year'])]=x
def conv(x,typ):
    sv={}
    for n,m,u in x['offers']:
        s=jwlib.MINE.get(n)
        if s and m=='FLATRATE' and s not in sv: sv[s]=jwlib.unwrap(u)
    return {'title':x['title'],'year':x['year'],'type':typ,'services':list(sv),'links':sv,'synopsis':(x['desc'] or '').strip(),'genres':[jwlib.GEN.get(g,g) for g in x['genres']],'imdb':x['imdb'],'tmdb':str(x['tmdb']),'justwatch':'https://www.justwatch.com'+x['path'],'posterUrl':x['poster'],'fullPath':x['path'],'slug':x['path'].rstrip('/').split('/')[-1]}
def lookup(title,year,typ):
    alts={"Howl's Moving Castle":"Hauru no ugoku shiro"}
    for t in (title,alts.get(title)):
        if not t: continue
        x=B.get(('MOVIE' if typ=='movie' else 'SHOW',t.lower(),year))
        if x and x['tmdb']:
            h=conv(x,typ)
            if h['services']: return h
    c=cache.get(f"{typ}|{title}|{year}")
    return c
def build(entries,typ,prefix,label,limit=50):
    out=[];drop=[]
    for e in entries:
        title,year,why=e[:3]; tag=e[3] if len(e)>3 else None
        h=lookup(title,year,typ)
        if not h or not h['services'] or not h.get('imdb') or not h.get('posterUrl'): drop.append((title,'unavailable')); continue
        if int(h['tmdb']) in curall: drop.append((title,'current')); continue
        sv=seen(h['title'],h['tmdb'])
        if sv and not (h['title']=='X' ): drop.append((title,'SEEN')); continue
        if len(out)>=limit: drop.append((title,'surplus')); continue
        it={'title':title,'year':h['year'],'type':typ,'services':h['services'],'links':h['links'],'poster':None,'why':why,'synopsis':h['synopsis'],'genres':h['genres'],'imdb':h['imdb'],'tmdb':int(h['tmdb']),'justwatch':h['justwatch']}
        if tag: it['tag']=tag
        tmp=dict(h); jwlib.download_poster(tmp,prefix); it['poster']=tmp['poster']
        out.append(it)
    return out,drop
mv,d1=build(MOV,'movie','movie','Movies')
sh,d2=build(SHO,'show','show','Shows')
print('dropped movies',d1); print('dropped shows',d2)
print(len(mv),len(sh))
hz=lambda L:sum('Horror' in i['genres'] for i in L)
print('movie horror',hz(mv),'explore',sum(i.get('tag')=='explore' for i in mv),'show horror',hz(sh))
print('horror movies',[i['title'] for i in mv if 'Horror' in i['genres']])
print('horror shows',[i['title'] for i in sh if 'Horror' in i['genres']])
json.dump({'movies':mv,'shows':sh},open('/workspace/wk1128/new_lists.json','w'),indent=1,ensure_ascii=False)

import os
import json,sys,re
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from seen import seen
import jwlib
cur=json.load(open(os.environ.get('SHIELD_REPO','/workspace/shield-recs/')+'recs.json'))
curall={(i['type'], int(i['tmdb'])) for r in cur['rows']+[cur['anime']] for i in r['items']}
def load(typ):
    L=json.load(open(f'browse_{typ}.json')); out=[]
    for i,x in enumerate(L):
        if not x['tmdb'] or (typ.lower(), int(x['tmdb'])) in curall: continue
        sv={}
        for n,m,u in x['offers']:
            s=jwlib.MINE.get(n)
            if s and m=='FLATRATE' and s not in sv: sv[s]=jwlib.unwrap(u)
        if not sv: continue
        g=[jwlib.GEN.get(a,a) for a in x['genres']]
        if set(g)&{'Documentary','Music','Reality','Sport'}: continue
        if 'star wars' in x['title'].lower(): continue
        if seen(x['title'],x['tmdb'],typ,x['year']): continue
        x['rank']=i; x['svc']=sv; x['g']=g; out.append(x)
    return out
if __name__=='__main__':
    typ=sys.argv[1]; a,b=int(sys.argv[2]),int(sys.argv[3])
    L=load(typ); print(len(L))
    for x in L[a:b]: print(f"{x['title']} {x['year']} {''.join(c[:3]+',' for c in x['g'])}"[:90], '|', ','.join(s[:3] for s in x['svc']))

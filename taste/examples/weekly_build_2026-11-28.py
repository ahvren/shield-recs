import json,os,sys,subprocess,time,datetime
sys.path.insert(0,'/workspace/shield-recs/taste/tools'); os.chdir('/workspace/shield-recs/taste/tools')
import jwlib
from jwq import q
from seen import seen
R='/workspace/shield-recs/'
os.environ['SHIELD_PENDING']='/workspace/wk1128/pending.jsonl'
cur=json.load(open(R+'recs.json'))
prev=json.loads(subprocess.check_output(['git','-C',R,'show','baa009c:recs.json']))
OLD={}
for src in (prev,cur):   # cur wins
    for r in src['rows']+[src['anime']]:
        for i in r['items']: OLD[(r['label'],i['title'])]=i
cache=json.load(open('/workspace/wk1128/cache.json'))
MOV="""John Wick: Chapter 4|The Hobbit: The Desolation of Smaug|Kingdom of the Planet of the Apes|Deadpool & Wolverine|Wrath of Man|Barbarian|The Gangster, the Cop, the Devil*|The Hunger Games: The Ballad of Songbirds & Snakes|Shang-Chi and the Legend of the Ten Rings|The Covenant|Sicario|Kubi*|Pearl|Heat|Air Force One|13 Assassins*|The Ministry of Ungentlemanly Warfare|The Bourne Supremacy|Longlegs|The Handmaiden*|Point Break|Avatar: Fire and Ash|Rebel Ridge|Twilight of the Warriors: Walled In*|Raiders of the Lost Ark|The Substance|Lady Snowblood*|Gladiator II|Wind River|X-Men: First Class|Infernal Affairs*|It Follows|The Running Man|Seven Samurai*|Reservoir Dogs|Aliens|Source Code|The Conjuring: The Devil Made Me Do It|Yojimbo*|Crime 101|Green Room|The Beekeeper|Red Cliff*|They Live|Cliffhanger|Akira*|The 13th Warrior|Smile|Exhuma*|Battle Royale II: Requiem""".split('|')
SHO="""Blade Runner 2099|Band of Brothers|The Gentlemen|The Expanse|The Night Manager|Alien: Earth|Loki|Boardwalk Empire|Peaky Blinders|Mayor of Kingstown|The Americans|All of Us Are Dead|Blue Eye Samurai|Person of Interest|The Lord of the Rings: The Rings of Power|Hunters|The Last Kingdom|Black Doves|The Shield|Fauda|D.P.|Mr Inbetween|American Primeval|Godless|Legion|Snowpiercer|Colony|11.22.63|Lost|Fringe|The Haunting of Bly Manor|The X-Files|Luther|Dark Winds|Bosch|Them|Dracula|Godfather of Harlem|Black Rabbit|The Old Man|Ripley|The Penguin|Power|24|Prison Break|Leverage|Supernatural|Gen V|Paradise|Pantheon""".split('|')
an=[i['title'] for i in cur['anime']['items']]
drop={'Witch Hat Atelier','Guimi Zhi Zhu','Sword of the Demon Hunter'}
an=[t for t in an if t not in drop]
for pos,t in [(11,'Kaiji'),(16,'Deadman Wonderland'),(29,'Platinum End')]: an.insert(pos,t)
ANI=an
NEW={('Movies','X-Men: First Class'):(2011,"Next X-Men film in release order after Origins (7): Professor X and Magneto's early days during the Cuban Missile Crisis. The best of the prequels."),
('Movies','Pearl'):(2022,"Next after X (8): Ti West's prequel gives the farmhouse killer her origin story. Mia Goth is sensational in a gory, Technicolor nightmare."),
('Movies','Battle Royale II: Requiem'):(2003,"Next after Battle Royale (9.5): the survivors wage war on the adults. Much weaker than the original, but it's the next chapter."),
('Shows','All of Us Are Dead'):(2022,"A zombie outbreak starts in a Korean high school and the students fight to escape. Fast, brutal and heartfelt; for the Battle Royale (9.5) fan."),
('Shows','D.P.'):(2021,"A conscript hunts deserters in the Korean army. Gritty, dark and darkly funny; a grounded look at the system."),
('Anime','Kaiji'):(2007,"A broke gambler is dragged into deadly high-stakes games. Brutal psychological survival thrills; Battle Royale (9.5) and Death Note energy."),
('Anime','Deadman Wonderland'):(2010,"A boy is framed for a massacre and forced into a prison that runs deadly games. Dark, bloody survival action."),
('Anime','Platinum End'):(2021,"Angels give humans powers and set them against each other in a deadly contest. Death Note creators' battle-royale thriller.")}
def verify(it,typ):
    want='MOVIE' if typ=='movie' else 'SHOW'
    for qs in [it['title'],f"{it['title']} {it['year']}"]:
        res=None
        for k in range(4):
            try: res=q(qs); break
            except Exception: time.sleep(3)
        if not res: continue
        for e in res['data']['popularTitles']['edges']:
            n=e['node'];ext=n['content'].get('externalIds') or {}
            if str(ext.get('tmdbId'))==str(it['tmdb']) and n['objectType']==want:
                s={}
                for o in n['offers']:
                    if o['monetizationType']!='FLATRATE': continue
                    m=jwlib.MINE.get(o['package']['clearName'])
                    if m and m not in s: s[m]=jwlib.unwrap(o['standardWebURL'])
                return s
    return None
from concurrent.futures import ThreadPoolExecutor
problems=[]
def mk(label,typ,prefix,names):
    items=[]
    for n in names:
        tag=None
        if n.endswith('*'): n=n[:-1]; tag='explore'
        if (label,n) in NEW:
            yr,why=NEW[(label,n)]
            h=cache.get(f"{typ}|{n}|{yr}") or cache.get(f"{typ}|{ {'Kaiji':'Kaiji: Ultimate Survivor','Platinum End':'Platinum End'}.get(n,n)}|{yr}")
            assert h,(label,n)
            if seen(h['title'],h['tmdb']) and n not in ('X-Men: First Class',) : print('SEEN?',n)
            it={'title':n,'year':h['year'],'type':typ,'services':h['services'],'links':h['links'],'poster':None,'why':why,'synopsis':h['synopsis'],'genres':h['genres'],'imdb':h['imdb'],'tmdb':int(h['tmdb']),'justwatch':h['justwatch']}
            tmp=dict(h); jwlib.download_poster(tmp,prefix); it['poster']=tmp['poster']
        else:
            it=dict(OLD[(label,n)]) 
            s=seen(it['title'],it['tmdb'])
            if s: problems.append(('SEEN',label,n,s))
        if tag: it['tag']=tag
        elif 'tag' in it: del it['tag']
        items.append(it)
    return items
mv=mk('Movies','movie','movie',MOV); sh=mk('Shows','show','show',SHO); an_=mk('Anime','show','anime',ANI)
allit=[('movie',i) for i in mv]+[('show',i) for i in sh+an_]
with ThreadPoolExecutor(6) as ex: res=list(ex.map(lambda a:verify(a[1],a[0]),allit))
for (typ,i),s in zip(allit,res):
    if not s: problems.append(('NOT VERIFIED',i['title']))
    else:
        if set(s)!=set(i['services']): print('svc change',i['title'],i['services'],'->',list(s))
        i['services']=list(s); i['links']=s
for L,n in ((mv,'movies'),(sh,'shows'),(an_,'anime')):
    ids=[i['tmdb'] for i in L]; assert len(L)==50 and len(set(ids))==50,(n,len(L),len(set(ids)))
hz=lambda L:sum('Horror' in i['genres'] for i in L)
print('movie horror',hz(mv),'explore',sum(i.get('tag')=='explore' for i in mv),'show horror',hz(sh),'anime horror',hz(an_))
print('horror movies',[i['title'] for i in mv if 'Horror' in i['genres']])
print('horror shows',[i['title'] for i in sh if 'Horror' in i['genres']])
print('problems',problems)
recs=dict(cur); recs['rows']=[{**cur['rows'][0],'items':mv},{**cur['rows'][1],'items':sh}]; recs['anime']={**cur['anime'],'items':an_}
json.dump({'recs':recs,'problems':problems},open('/workspace/wk1128/out3.json','w'),indent=2,ensure_ascii=False)

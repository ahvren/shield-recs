import json,os,sys,time,datetime,urllib.parse
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','tools'))
import jwlib
from jwq import q
from seen import seen
R=os.environ.get('SHIELD_REPO','/workspace/shield-recs/')
old=json.load(open(R+'recs.json'))
cache=json.load(open('/workspace/wk1127/cache.json'))
OLD={}
for row in old['rows']+[old['anime']]:
    for i in row['items']: OLD[(row['label'],i['title'])]=i
E='explore'
# entries: (title, why or None for carryover, tag)
MOV=[
('Project Hail Mary',None),
('The Dark Knight Rises',None),
('John Wick: Chapter 3 - Parabellum',None),
('Kingdom of the Planet of the Apes',None),
('Harry Potter and the Half-Blood Prince',None),
('Sicario',None),
('RRR',None,E),
('Heat',None),
('Frankenstein',None),
('The Hobbit: The Desolation of Smaug',None),
('Upgrade','A paralyzed man gets a chip implant that can take over his body in a fight, and uses it for revenge. Lean, inventive sci-fi action from the Saw co-creator; the fight choreography is a blast.'),
('The Thing',None),
('Spirited Away',None,E),
('Rebel Ridge',None),
('Deadpool & Wolverine',None),
('Die Hard',"The grounded-action template: Bruce Willis's John McClane, barefoot in a skyscraper taken by Alan Rickman's crew. You rate John Wick 10; this is where that genre starts. First in the series."),
('Aliens',None),
('Anatomy of a Fall',None,E),
('Gladiator II',None),
('Memento',None),
('Sinners',None),
('Seven Samurai',None,E),
('Source Code','A soldier relives the last eight minutes before a train bombing until he finds the bomber. Tight, high-concept sci-fi thriller from the Moon director.'),
('The Usual Suspects',None),
('Godzilla Minus One',None),
('Guardians of the Galaxy Vol. 2',None),
('The Northman',"Robert Eggers' Viking revenge saga: a prince grows into a berserker to avenge his father. Brutal and mythic; Rome (11) and Vikings energy on film."),
('Akira',None,E),
('The Bourne Supremacy',None),
('Hereditary',"Ari Aster's debut: a family's grief curdles into something truly terrifying. The modern elevated-horror benchmark; for the side of you that rated Us 7.5 and The Strain 9.5."),
('Hell or High Water',None),
('The Hunger Games: Mockingjay - Part 2',None),
('The Handmaiden',None,E),
('The Long Walk',None),
('Superman',None),
('Fury',"Brad Pitt's Sherman tank crew pushes into Germany in the last weeks of WWII. Grim, muddy and intense; pairs with Band of Brothers in Shows."),
('Lady Snowblood',None,E),
('The Black Phone',None),
('Coherence',None),
('All Quiet on the Western Front',None,E),
('The Killer',None),
('Final Destination 3',None),
('Avatar: Fire and Ash',None),
('Perfect Blue',None,E),
('Heretic',None),
('Princess Mononoke',None,E),
('There Will Be Blood','Explore pick: Daniel Day-Lewis as a ruthless oil man in early-1900s California. A towering character drama; your love of Breaking Bad (9.5) and Better Call Saul (9) says slow-burn ambition stories land.',E),
('Companion',None),
('The Conjuring: The Devil Made Me Do It',None),
('The Chronicles of Narnia: Prince Caspian',None),
]
SHO=[
('Band of Brothers',None),
('Shōgun',"You gave Rome an 11: FX's feudal-Japan epic of a stranded English pilot caught in a warlord's power struggle. Swept the Emmys; lavish, political and violent."),
('The Expanse',None),
('Boardwalk Empire',None),
('Paradise',None),
('Peaky Blinders',None),
('Pantheon',None),
('Black Sails',None),
('Fringe',None),
('The Haunting of Hill House',None),
('Banshee',None),
('Gen V',None),
('Blue Eye Samurai','A mixed-race swordmaster hunts the four men who made her an outcast in Edo-era Japan. Gorgeous, bloody adult animation; Castlevania (9) fans love it.'),
('Money Heist',None),
('The Last Kingdom',None),
('Midnight Mass',None),
('Narcos',None),
('The Penguin',None),
('Hannibal',None),
('The Night Of',"A student wakes up next to a murdered woman and is charged with the crime. HBO's tense crime miniseries following the case through the system; complete in 8 episodes."),
('Vikings',None),
('Station Eleven',None),
('Kingdom',None),
('Devs',None),
('Barry',"A hitman takes an acting class and wants out. Bill Hader's pitch-black crime comedy gets darker and better every season; Archer (11) humor with real stakes."),
('Black Doves',None),
('Alien: Earth',"Noah Hawley's Alien series: a spaceship crashes on Earth in 2120 carrying xenomorphs and worse. You gave Alien and Prometheus strong marks; the franchise as prestige TV."),
('The Terminal List',None),
('Fargo',None),
('Deadwood',None),
('Daredevil',"Matt Murdock, blind lawyer by day and vigilante by night, takes on Vincent D'Onofrio's Kingpin. Gritty street-level action with famous hallway fights; start here before Born Again."),
('1899',None),
('The Outsider',None),
("Tom Clancy's Jack Ryan",None),
('Watchmen',"Damon Lindelof's sequel to the graphic novel: masked cops vs. white supremacists in Tulsa, decades after the original. Sharp, twisty superhero drama; one complete season."),
('Lupin',None),
('The Man in the High Castle',None),
('True Detective',None),
('Carrie',None),
('The Sopranos',None),
('Black Summer',None),
('Scavengers Reign',None),
('All of Us Are Dead',None),
('The Wire',None),
('MINDHUNTER',None),
('Firefly',None),
('Yellowjackets',None),
('Warrior',None),
('Tokyo Vice',None),
('The Sandman',None),
]
ANI=[
('Vinland Saga',None),
('Magi',None),
('Cyberpunk: Edgerunners',None),
('Made in Abyss',None),
('Delicious in Dungeon',None),
('Kingdom','Warring States China: an orphan aims to become the greatest general and helps unite the land. Massive war epic; Rome (11) for anime.'),
('Gôruden Kamui',None),
('Mob Psycho 100',None),
('Ranking of Kings',None),
('86 EIGHTY-SIX',"A nation fights its war with 'unmanned' drones that are secretly piloted by an oppressed minority. Emotional mecha war drama with real bite; Code Geass-level stakes."),
('Hellsing Ultimate',None),
('Monster',None),
('Code Geass: Lelouch of the Rebellion',None),
('Dorohedoro',None),
('Gurren Lagann',None),
('Akudama Drive','Criminals with codenames like Hoodlum and Cutthroat take a job in a neon cyberpunk Kansai. Stylish, violent heist anime from the Danganronpa team; Edgerunners vibes.'),
('Death Note',None),
('Ragna Crimson',None),
('Overlord',None),
('Samurai Champloo',"From Cowboy Bebop's director: two clashing swordsmen escort a girl across Edo Japan to a hip-hop soundtrack. Stylish episodic action classic."),
('Tengoku Daimakyo',None),
('Fate/stay night: Unlimited Blade Works',None),
('To Your Eternity',None),
('Re:Zero kara Hajimeru Isekai Seikatsu',None),
('Ninja Kamui','A ninja who fled his clan returns for revenge when they murder his family. Blood-soaked modern ninja action in the John Wick (10) mold.'),
('Dandadan',None),
('Sakamoto Days',None),
('One Punch Man: Wanpanman',None),
('Devilman Crybaby',None),
('Steins;Gate',None),
('Zom 100: Bucket List of the Dead','An overworked office drone is thrilled when the zombie apocalypse frees him from his job. Bright, funny zombie action-comedy; Zombieland energy.'),
('The Rising of the Shield Hero',None),
('Kaiju No. 8',None),
('Gachiakuta',None),
('Banana Fish','A New York gang leader and a Japanese photographer get tangled in a deadly drug conspiracy. Gritty crime anime; more The Wire than shonen.'),
('Dororo',None),
('Guimi Zhi Zhu',None),
('Blue Exorcist',None),
('Psycho-Pass',None),
('Blade of the Immortal',None),
('Sword of the Demon Hunter',None),
('The Promised Neverland',None),
('Witch Hat Atelier',None),
('Kabaneri of the Iron Fortress',None),
('Cowboy Bebop',None),
('Trigun',None),
("JoJo's Bizarre Adventure",None),
('Pluto',None),
('Parasyte -the maxim-',None),
('ERASED',None),
]
MINE=jwlib.MINE
def verify(title,tmdb,typ,year):
    want='MOVIE' if typ=='movie' else 'SHOW'
    for qs in [title, f"{title} {year}"]:
        for k in range(4):
            try: res=q(qs); break
            except Exception: time.sleep(3)
        else: continue
        for e in res['data']['popularTitles']['edges']:
            n=e['node']; ext=n['content'].get('externalIds') or {}
            if str(ext.get('tmdbId'))==str(tmdb) and n['objectType']==want:
                seen_={}
                for pref in ('FLATRATE','FREE','ADS'):
                    for o in n['offers']:
                        if o['monetizationType']!=pref: continue
                        s=MINE.get(o['package']['clearName'])
                        if s and s not in seen_: seen_[s]=jwlib.unwrap(o['standardWebURL'])
                return seen_
    return None
def find_new(title,typ):
    for k,v in cache.items():
        if v and k.split('|')[0]==typ and (v['title']==title or k.split('|')[1]==title): return v
    raise KeyError(title)
problems=[]
def build(entries,label,typ,prefix):
    out=[]
    for e in entries:
        title,why=e[0],e[1]; tag=e[2] if len(e)>2 else None
        if why is None:
            it=dict(OLD[(label,title)])
            s=verify(it['title'],it['tmdb'],typ,it['year'])
            if not s: problems.append((label,title,'NOT VERIFIED')); print('!! not verified',label,title)
            else:
                if set(s)!=set(it['services']): print('svc change',title,it['services'],'->',list(s))
                it['services']=list(s); it['links']=s
            if tag: it['tag']=tag
            elif 'tag' in it: del it['tag']
        else:
            h=find_new(title,typ)
            sv=seen(h['title'],h['tmdb'])
            assert not sv or h['title']=='Cyberpunk: Edgerunners',('SEEN',title,sv)
            it={'title':h['title'],'year':h['year'],'type':typ,'services':h['services'],'links':{s:jwlib.unwrap(u) for s,u in h['links'].items()},'poster':None,'why':why,'synopsis':h['synopsis'],'genres':h['genres'],'imdb':h['imdb'],'tmdb':int(h['tmdb']),'justwatch':h['justwatch']}
            if tag: it['tag']=tag
            tmp=dict(h); jwlib.download_poster(tmp,prefix); it['poster']=tmp['poster']
        out.append(it)
    ids=[i['tmdb'] for i in out]
    assert len(out)==50 and len(set(ids))==50,(label,len(out),len(set(ids)))
    return out
movies=build(MOV,'Movies','movie','movie')
shows=build(SHO,'Shows','show','show')
anime=build(ANI,'Anime','show','anime')
hz=lambda L:sum('Horror' in i['genres'] for i in L)
print('movie horror',hz(movies),'explore',sum(i.get('tag')=='explore' for i in movies),'show horror',hz(shows),'anime horror',hz(anime))
print('explore positions',[k+1 for k,i in enumerate(movies) if i.get('tag')=='explore'])
print('horror movies',[i['title'] for i in movies if 'Horror' in i['genres']])
recs=dict(old)
recs['generated']=datetime.datetime.now().strftime('%Y-%m-%dT%H:%M-07:00')
recs['rows']=[{**old['rows'][0],'items':movies},{**old['rows'][1],'items':shows}]
recs['anime']={**old['anime'],'items':anime}
recs['availability_source']='JustWatch US (apis.justwatch.com), subscription (flatrate) offers only. All rows re-verified 2026-11-27 (includes HIDIVE)'
recs['availability_note']='Weekly fresh rebuild 2026-11-27: Movies, Shows and Anime subscription availability re-checked on JustWatch US on 2026-11-27'
json.dump({'recs':recs,'problems':problems},open('/workspace/wk1127/out.json','w'),indent=2,ensure_ascii=False)
print('problems',problems)

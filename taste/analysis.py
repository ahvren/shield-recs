import numpy as np, collections, statistics as st
from data import ROWS
P=[r for r in ROWS if r['qual'] in ('exact','season')]
def grp(m): return {'movie':'Live-action film','anim_movie':'Animated film (Western)','anime_movie':'Anime film','tv':'Live-action series','tvanim':'Western adult animation','anime':'Anime series'}[m]
def summ(xs):
    a=np.array(xs); return dict(n=len(a),mean=round(a.mean(),2),median=float(np.median(a)),sd=round(a.std(ddof=1),2) if len(a)>1 else 0,ge10=round(100*(a>=10).mean()),le6=round(100*(a<=6).mean()))
def line(name,xs): s=summ(xs); return f"| {name} | {s['n']} | {s['mean']} | {s['median']} | {s['sd']} | {s['ge10']}% | {s['le6']}% |"
H="| Group | n | mean | median | SD | share >=10 | share <=6 |\n|---|---|---|---|---|---|---|"
out=[]
allx=[r['score'] for r in P]
out.append("## Overall (primary set: exact whole-title + exact season-block scores)\n"+H); out.append(line('All',allx))
q=np.percentile(allx,[10,25,50,75,90,95]); out.append(f"\nPercentiles 10/25/50/75/90/95: {q}")
c=collections.Counter(allx); out.append("Score histogram: "+', '.join(f"{k:g}:{c[k]}" for k in sorted(c)))
# percentile rank of anchor scores
for v in [7,8,8.5,9,9.5,10,11]:
    out.append(f"  score {v}: {round(100*np.mean(np.array(allx)<v))}% of titles below, {round(100*np.mean(np.array(allx)>=v))}% at/above")
out.append("\n## By medium\n"+H)
for m in ['movie','anim_movie','anime_movie','tv','tvanim','anime']:
    out.append(line(grp(m),[r['score'] for r in P if r['medium']==m]))
out.append(line('All films',[r['score'] for r in P if 'movie' in r['medium']]))
out.append(line('All series',[r['score'] for r in P if 'movie' not in r['medium']]))
out.append("\n## By tag (all media; a title can carry several tags)\n"+H)
tags=collections.Counter(t for r in P for t in r['tags'])
rowsT=[]
for t,n in tags.items():
    if n>=5: xs=[r['score'] for r in P if t in r['tags']]; rowsT.append((np.mean(xs),t,xs))
for m,t,xs in sorted(rowsT,reverse=True): out.append(line(t,xs))
out.append("\n## Tag x medium (films vs series), tags with n>=4 in both\n| tag | films n | films mean | series n | series mean |\n|---|---|---|---|---|")
for t in sorted(tags):
    f=[r['score'] for r in P if t in r['tags'] and 'movie' in r['medium']]; s=[r['score'] for r in P if t in r['tags'] and 'movie' not in r['medium']]
    if len(f)>=4 and len(s)>=4: out.append(f"| {t} | {len(f)} | {np.mean(f):.2f} | {len(s)} | {np.mean(s):.2f} |")
out.append("\n## Live-action films by release era\n"+H)
for lo,hi,lab in [(1970,1989,'1975-1989'),(1990,1999,'1990s'),(2000,2009,'2000s'),(2010,2019,'2010s'),(2020,2030,'2020s')]:
    out.append(line(lab,[r['score'] for r in P if r['medium']=='movie' and lo<=r['year']<=hi and r['year']>0]))
# comedy split
com=[r for r in P if 'comedy' in r['tags'] and 'movie' in r['medium']]
genre_com=[r['score'] for r in com if set(r['tags'])&{'scifi','horror','fantasy','action','superhero','spoof','satire','crime'}]
pure=[r['score'] for r in com if not set(r['tags'])&{'scifi','horror','fantasy','action','superhero','spoof','satire','crime'}]
out.append("\n## Film comedy split\n"+H); out.append(line('Comedy mixed with genre/spoof/satire',genre_com)); out.append(line('Comedy without genre hook (studio/sports/romance/improv)',pure))
out.append("pure comedies: "+', '.join(f"{r['title']} {r['score']:g}" for r in com if not set(r['tags'])&{'scifi','horror','fantasy','action','superhero','spoof','satire','crime'}))
# anime split
an=[r for r in P if r['medium']=='anime']
out.append("\n## Anime\n"+', '.join(f"{r['title']} {r['score']:g}" for r in sorted(an,key=lambda r:-r['score'])))
dark=[r['score'] for r in an if 'dark' in r['tags'] or 'horror' in r['tags']]; rest=[r['score'] for r in an if not ('dark' in r['tags'] or 'horror' in r['tags'])]
out.append(H); out.append(line('Anime: grim/gore-forward (AoT, Chainsaw Man, JJK, Tokyo Ghoul)',dark)); out.append(line('Anime: other',rest))
# sequels
fr={'LOTR':['The Lord of the Rings: The Fellowship of the Ring','The Lord of the Rings: The Two Towers','The Lord of the Rings: The Return of the King'],
'Pirates':['Pirates of the Caribbean: The Curse of the Black Pearl',"Pirates of the Caribbean: Dead Man's Chest",'Pirates of the Caribbean: Dead Men Tell No Tales'],
'Rush Hour':['Rush Hour','Rush Hour 2','Rush Hour 3'],'Raimi Spider-Man':['Spider-Man (2002)','Spider-Man 2 (2004)','Spider-Man 3 (2007)'],
'Zombieland':['Zombieland','Zombieland: Double Tap'],'Enola Holmes':['Enola Holmes','Enola Holmes 2'],'Kingsman':['Kingsman: The Secret Service','Kingsman: The Golden Circle'],
'Deadpool':['Deadpool','Deadpool 2'],'Kill Bill':['Kill Bill: Vol. 1','Kill Bill: Vol. 2'],'28 Days':['28 Days Later','28 Weeks Later'],'Apes':['Dawn of the Planet of the Apes','War for the Planet of the Apes'],
'Riddick':['Pitch Black','The Chronicles of Riddick','Riddick'],'Elm Street':['A Nightmare on Elm Street (1984)','A Nightmare on Elm Street 2'],'Avengers':['Avengers: Infinity War','Avengers: Endgame'],
'Austin Powers':['Austin Powers: International Man of Mystery','Austin Powers: The Spy Who Shagged Me','Austin Powers in Goldmember'],'Blade Runner':['Blade Runner: The Final Cut','Blade Runner 2049'],'Cloverfield':['Cloverfield','10 Cloverfield Lane','The Cloverfield Paradox']}
S={r['title']:r['score'] for r in P}
out.append("\n## Film franchises (release order)")
d=[]
for k,v in fr.items():
    sc=[S[x] for x in v]; d+= [s-sc[0] for s in sc[1:]]; out.append(f"- {k}: {' -> '.join(f'{s:g}' for s in sc)}")
out.append(f"Mean change, later entries vs first entry: {np.mean(d):+.2f} (n={len(d)}); later entry lower in {sum(x<0 for x in d)}, equal {sum(x==0 for x in d)}, higher {sum(x>0 for x in d)}")
# simple ridge model, LOO
tl=[t for t,n in tags.items() if n>=5]; meds=sorted(set(r['medium'] for r in P))
def feat(r): return [1.0]+[1.0 if r['medium']==m else 0.0 for m in meds[1:]]+[1.0 if t in r['tags'] else 0.0 for t in tl]
X=np.array([feat(r) for r in P]); y=np.array(allx)
lam=3.0
def fit(X,y):
    I=np.eye(X.shape[1]); I[0,0]=0; return np.linalg.solve(X.T@X+lam*I,X.T@y)
err=[];base=[]
for i in range(len(y)):
    m=np.ones(len(y),bool); m[i]=False; w=fit(X[m],y[m]); err.append(X[i]@w-y[i]); base.append(np.median(y[m])-y[i])
err=np.array(err);base=np.array(base)
out.append(f"\n## Ridge model on medium+tags (lambda={lam}), leave-one-out\nRMSE model {np.sqrt((err**2).mean()):.2f}, MAE {np.abs(err).mean():.2f}; baseline (predict median) RMSE {np.sqrt((base**2).mean()):.2f}, MAE {np.abs(base).mean():.2f}")
out.append(f"Share of titles predicted within +/-1.0: model {round(100*np.mean(np.abs(err)<=1))}%, baseline {round(100*np.mean(np.abs(base)<=1))}%")
w=fit(X,y); names=['intercept']+['medium:'+m for m in meds[1:]]+['tag:'+t for t in tl]
out.append("Coefficients (relative to live-action... baseline medium=%s):"%meds[0]); out.append(', '.join(f"{n} {c:+.2f}" for n,c in sorted(zip(names,w),key=lambda z:-z[1])))
# largest residuals
w_all=w; res=sorted(((y[i]-X[i]@w_all,P[i]['title'],y[i],X[i]@w_all) for i in range(len(y))))
out.append("\nBiggest negative surprises (actual - tag-model):"); out+= [f"- {t}: actual {a:g}, model {p:.1f}, resid {r:+.1f}" for r,t,a,p in res[:12]]
out.append("\nBiggest positive surprises:"); out+= [f"- {t}: actual {a:g}, model {p:.1f}, resid {r:+.1f}" for r,t,a,p in res[-12:][::-1]]
# qualified rows
out.append("\n## Qualified rows (excluded from primary stats)")
for r in ROWS:
    if r['qual'] not in ('exact','season'):
        out.append(f"- {r['title']}: {r['lo']:g}" + (f"-{r['hi']:g}" if r['hi']!=r['lo'] else '') + f" ({r['qual']})")
# sensitivity incl approx/recalled/sofar
X2=[r['score'] if r['score'] is not None else (r['lo']+r['hi'])/2 for r in ROWS if r['qual']!='episode']
out.append(f"\nSensitivity: including approx/so-far/recalled and range midpoints (no episode rows): n={len(X2)}, mean {np.mean(X2):.2f}, median {np.median(X2):g}")
X3=[r['score'] for r in P if r['qual']=='exact']; out.append(f"Whole-title exact only (no season blocks): n={len(X3)}, mean {np.mean(X3):.2f}, median {np.median(X3):g}")
open('stats.md','w').write('\n'.join(out)); print('\n'.join(out))

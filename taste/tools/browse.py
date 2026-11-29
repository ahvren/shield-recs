import json,urllib.request,sys,time
def gq(query,vars):
    body=json.dumps({"query":query,"variables":vars}).encode()
    for k in range(4):
        try:
            r=urllib.request.Request("https://apis.justwatch.com/graphql",body,{"Content-Type":"application/json","User-Agent":"Mozilla/5.0"})
            return json.load(urllib.request.urlopen(r,timeout=60))
        except Exception as ex: time.sleep(3)
    raise
Q='''query B($c:Country!,$l:Language!,$f:TitleFilter,$after:String){popularTitles(country:$c,first:100,after:$after,filter:$f,sortBy:POPULAR){pageInfo{endCursor hasNextPage} edges{node{id objectType content(country:$c,language:$l){title fullPath originalReleaseYear genres{shortName} externalIds{tmdbId imdbId} posterUrl shortDescription} offers(country:$c,platform:WEB){monetizationType standardWebURL package{clearName}}}}}}'''
typ,pages=sys.argv[1],int(sys.argv[2])
out=[];after=None
for p in range(pages):
    r=gq(Q,{"c":"US","l":"en","f":{"objectTypes":[typ],"packages":["nfx","amp","hbm","dnp","hlu","cru","hid"] ,"monetizationTypes":["FLATRATE"]},"after":after})
    d=r['data']['popularTitles']
    for e in d['edges']:
        n=e['node'];c=n['content']
        out.append({'title':c['title'],'year':c['originalReleaseYear'],'tmdb':(c['externalIds'] or {}).get('tmdbId'),'imdb':(c['externalIds'] or {}).get('imdbId'),'genres':[g['shortName'] for g in c['genres']],'path':c['fullPath'],'poster':c['posterUrl'],'desc':c.get('shortDescription'),'offers':[(o['package']['clearName'],o['monetizationType'],o['standardWebURL']) for o in n['offers']]})
    after=d['pageInfo']['endCursor']
    if not d['pageInfo']['hasNextPage']: break
json.dump(out,open(f'browse_{typ}.json','w'))
print(len(out))

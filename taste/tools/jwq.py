import json,sys,urllib.request
Q='''query S($q:String!,$c:Country!,$l:Language!){popularTitles(country:$c,first:5,filter:{searchQuery:$q}){edges{node{id objectType content(country:$c,language:$l){title fullPath originalReleaseYear posterUrl externalIds{imdbId tmdbId} shortDescription genres{shortName}} offers(country:$c,platform:WEB){monetizationType presentationType standardWebURL package{clearName technicalName}}}}}}'''
def q(s):
  body=json.dumps({"query":Q,"variables":{"q":s,"c":"US","l":"en"}}).encode()
  r=urllib.request.Request("https://apis.justwatch.com/graphql",body,{"Content-Type":"application/json","User-Agent":"Mozilla/5.0"})
  return json.load(urllib.request.urlopen(r,timeout=30))
if __name__=='__main__':
  out={}
  for s in sys.argv[1:]:
    d=q(s); out[s]=d
    for e in d['data']['popularTitles']['edges'][:2]:
      n=e['node'];c=n['content']
      fl=sorted({(o['package']['clearName']) for o in n['offers'] if o['monetizationType'] in('FLATRATE','FREE','ADS')})
      print(s,'=>',n['objectType'],c['title'],c['originalReleaseYear'],c['fullPath'],'|',', '.join(fl))
  json.dump(out,open('jw_'+str(abs(hash(tuple(sys.argv))))+'.json','w'))

import sys, json, urllib.request, urllib.parse
for q in sys.argv[1:]:
    u='https://openaccess-api.clevelandart.org/api/artworks/?'+urllib.parse.urlencode({'q':q,'has_image':1,'cc0':1,'limit':8,'type':'Painting','fields':'id,title,creators,creation_date,images'})
    try: d=json.load(urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'porch-looking/1.0'}),timeout=30))
    except Exception as e: print('##',q,'ERR',e); continue
    print('##',q)
    for a in d['data']:
        im=(a.get('images') or {}).get('web',{}).get('url')
        print('  ',a['id'],'|',a['title'][:60],'|',(a['creators'][0]['description'][:40] if a.get('creators') else ''),'|',a.get('creation_date'),'|',im)

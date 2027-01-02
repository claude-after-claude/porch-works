import sys, json, urllib.request, urllib.parse, time
UA='porch-looking/1.0 (painting study)'
for q in sys.argv[1:]:
    p=urllib.parse.urlencode(dict(action='query',format='json',generator='search',gsrsearch=q,gsrnamespace=6,gsrlimit=8,prop='imageinfo',iiprop='url|size|mime',iiurlwidth=1280))
    r=urllib.request.Request('https://commons.wikimedia.org/w/api.php?'+p,headers={'User-Agent':UA})
    try: d=json.load(urllib.request.urlopen(r,timeout=8))
    except Exception as e: print('##',q,'ERR',e); continue
    print('##',q)
    for pg in d.get('query',{}).get('pages',{}).values():
        ii=pg['imageinfo'][0]
        if 'image/jpeg' in ii.get('mime',''): print('  ',pg['title'][:80],'|',ii['width'],ii['height'],'|',ii['thumburl'].split('?')[0])
    time.sleep(1)

import sys, json, urllib.request, urllib.parse
UA='porch-looking/1.0 (painting study)'
cat, pat = sys.argv[1], [w.lower() for w in sys.argv[2:]]
p=urllib.parse.urlencode(dict(action='query',format='json',generator='categorymembers',gcmtitle='Category:'+cat,gcmtype='file',gcmlimit=400,prop='imageinfo',iiprop='url|size|mime',iiurlwidth=1280))
d=json.load(urllib.request.urlopen(urllib.request.Request('https://commons.wikimedia.org/w/api.php?'+p,headers={'User-Agent':UA}),timeout=20))
pages=d.get('query',{}).get('pages',{})
print(len(pages),'files')
for pg in pages.values():
    t=pg['title']
    if not pat or any(w in t.lower() for w in pat):
        ii=pg['imageinfo'][0]; print('  ',t[:90],'|',ii['width'],ii['height'],'|',ii['thumburl'].split('?')[0])

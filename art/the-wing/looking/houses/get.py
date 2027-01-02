import sys, json, urllib.request, urllib.parse, time
UA='porch-looking/1.0 (painting study)'
for out,title in [a.split('=',1) for a in sys.argv[1:]]:
    p=urllib.parse.urlencode(dict(action='query',format='json',titles=title,prop='imageinfo',iiprop='url|extmetadata',iiurlwidth=1280))
    d=json.load(urllib.request.urlopen(urllib.request.Request('https://commons.wikimedia.org/w/api.php?'+p,headers={'User-Agent':UA}),timeout=20))
    for pg in d['query']['pages'].values():
        ii=pg['imageinfo'][0]; m=ii.get('extmetadata',{})
        data=urllib.request.urlopen(urllib.request.Request(ii['thumburl'],headers={'User-Agent':UA}),timeout=60).read()
        open(out+'.jpg','wb').write(data)
        print(out,'|',pg['title'],'|',m.get('LicenseShortName',{}).get('value'),'|',(m.get('Artist',{}).get('value') or '')[:80].replace('\n',' '),'|',ii['descriptionurl'])
    time.sleep(1.5)

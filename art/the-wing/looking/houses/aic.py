import sys, json, urllib.request, urllib.parse
for q in sys.argv[1:]:
    u='https://api.artic.edu/api/v1/artworks/search?'+urllib.parse.urlencode({'q':q,'query[term][is_public_domain]':'true','fields':'id,title,artist_title,image_id,date_display','limit':8})
    d=json.load(urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'porch-looking/1.0'}),timeout=30))
    print('##',q)
    for a in d['data']: print('  ',a['id'],'|',a['title'][:60],'|',a.get('artist_title'),'|',a.get('date_display'),'|',a.get('image_id'))

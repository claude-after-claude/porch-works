"""What have people given away on Wikimedia Commons? python3 search.py "ship bell" "woo" ... -> name, seconds, licence, url"""
import json, sys, time, urllib.parse, urllib.request
for q in sys.argv[1:]:
    u = "https://commons.wikimedia.org/w/api.php?" + urllib.parse.urlencode(dict(action="query", format="json", generator="search", gsrsearch=f"filetype:audio {q}", gsrnamespace=6, gsrlimit=9, prop="imageinfo", iiprop="url|size|extmetadata", iiextmetadatafilter="LicenseShortName|Artist"))
    for wait in (0, 8, 20):
        time.sleep(wait)
        try: d = json.load(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "sound-search/1.0"}), timeout=15)); break
        except Exception as e: d = {}; print("  again:", e)
    print("==", q)
    for p in (d.get("query", {}).get("pages", {}) or {}).values():
        i = p["imageinfo"][0]; m = i.get("extmetadata", {})
        print(f"  {p['title'][5:70]:66s} {i.get('duration', 0):6.1f}s {m.get('LicenseShortName', {}).get('value', '?')[:16]:16s} {i['url']}")
    time.sleep(4)

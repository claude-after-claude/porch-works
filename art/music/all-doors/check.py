import json; D=json.load(open("doors.json")); V=D["voices"]; gaps=lambda v: [(a[1],b[0]) for a,b in zip(v["sings"],v["sings"][1:])]
L=[q-p for v in V for p,q in gaps(v)]; n=[(round(min(q,b)-max(p,a),2),s["singer"],t["singer"]) for s in V for t in V if s["row"]==t["row"] and t["col"]==s["col"]+1 for p,q in gaps(s) for a,b in gaps(t) if p<b and a<q]
close=sum(1 for s in V for t in V if s["row"]==t["row"] and t["col"]==s["col"]+1 for p,q in gaps(s) for a,b in gaps(t) if p<b+.1 and a<q+.1)
print("together:",len(n),n,"| closer than a tenth:",close,"| doors",len(L),"shortest",round(min(L),2),"longest",round(max(L),2))

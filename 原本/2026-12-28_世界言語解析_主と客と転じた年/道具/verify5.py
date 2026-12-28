import ws,cbeta,ndldl,re,json
ev={}
def srch(host,q,pat,n=3):
    r=ws.api(host,dict(action="query",list="search",srsearch='insource:"%s"'%q,srlimit="6",srnamespace="0"))
    ts=[x["title"] for x in r["query"]["search"]][:n]
    print("■",q,ts)
    if ts:
        for k,v in ws.texts(host,ts).items():
            if v:
                s=v["text"]; i=s.find(pat)
                if i>=0:
                    c=s[max(0,i-50):i+len(pat)+60].replace("\n","⏎"); print("  ",k,"｜",c); ev.setdefault(q,[]).append([k,v["revid"],c])
srch("zh.wikisource.org","自有主賓之辨","主賓之辨")
srch("zh.wikisource.org","以身為主，以物為客","以物為客")
srch("zh.wikisource.org","為主而不為客","為主而不為客")
srch("zh.wikisource.org","客神之盛行","客神")
srch("zh.wikisource.org","各自心精神","主客",1)
for q,w in [("即沒主客","T2075"),("客看主","T1985"),("見是主","")]:
    n,rs=cbeta.search(q); 
    for x in [y for y in rs if not w or y["work"]==w][:2]:
        k=cbeta.kwic(q,x["work"],x["juan"])["results"]; print("■",q,x["work"],x["title"],x["time_from"],re.sub("<.*?>","",k[0]["kwic"]) if k else ""); ev.setdefault(q,[]).append([x["work"],x["title"],k[0]["kwic"] if k else ""])
for k,kw in [("明六雑誌",{}),("主客",dict(since=1872,until=1876,classic=False,size=6))]:
    d=ndldl.search(k,since=kw.get("since",1874),until=kw.get("until",1876),size=8,classic=False); print(k,d.get("hit"),[(b["publishyear"],b["title"],b.get("volume")) for b in d["list"]])
json.dump(ev,open("verify5.json","w",encoding="utf-8"),ensure_ascii=False)

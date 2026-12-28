import urllib.request,urllib.parse,urllib.error,json,time,re,html,os,sys
SP="./corpus/"; UA={"User-Agent":"ResearchReader/1.0 (text study; low rate)"}
def get(u):
    for k in range(6):
        try: return urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=90).read().decode("utf-8","replace")
        except urllib.error.HTTPError as e:
            w=int(e.headers.get("Retry-After") or 0) if e.code in (429,503) else 0
            if e.code not in (429,503,500,502): raise
            time.sleep(max(w,20*(k+1)))
        except Exception: time.sleep(10*(k+1))
    raise RuntimeError("だめ "+u[:90])
def api(**k):
    k.update(format="json",maxlag=5); r=json.loads(get("https://zh.wikisource.org/w/api.php?"+urllib.parse.urlencode(k))); time.sleep(4); return r
def clean(w):
    w=re.sub(r"<!--.*?-->","",w,flags=re.S); w=re.sub(r"<ref[^>]*?/>|<ref.*?</ref>","",w,flags=re.S)
    w=re.sub(r"-\{([^{}]*)\}-",lambda m:re.sub(r"^.*?:","",m.group(1).split(";")[0]) if ":" in m.group(1) else m.group(1),w)
    w=re.sub(r"\{\{(?:另|\*|註|注|ruby|YL|SKchar|!)\|([^{}|]*)[^{}]*\}\}",r"\1",w)
    for _ in range(5): w=re.sub(r"\{\{[^{}]*\}\}","",w,flags=re.S)
    w=re.sub(r"\{\|.*?\|\}","",w,flags=re.S); w=re.sub(r"\[\[(?:Category|File|分類|分类|en|ja)[^\]]*\]\]","",w,flags=re.I); w=re.sub(r"\[\[(?:[^|\]]*\|)?([^\]]*)\]\]",r"\1",w)
    w=re.sub(r"<[^>]+>","",w); w=re.sub(r"'{2,}|^[=*#:;]+|=+$","",w,flags=re.M); return re.sub(r"\n\s*\n+","\n",html.unescape(w)).strip()
books=["論語","孟子","荀子","禮記","周易","道德經","老子","莊子","墨子","韓非子","管子","詩經","楚辭","尚書","黃帝內經","黃帝內經素問","黃帝內經靈樞","淮南子","呂氏春秋","春秋左氏傳","葬書","抱朴子","太平經","古詩十九首","唐詩三百首","陶淵明集","史記"]
log=open(SP+"log.txt","a",encoding="utf-8")
def say(*a): print(*a,flush=True); print(*a,file=log,flush=True)
for b in books:
    f=SP+"ws/%s.json"%b
    if os.path.exists(f): continue
    try:
        ts=[];c={}
        while True:
            r=api(action="query",list="allpages",apprefix=b,apfilterredir="nonredirects",aplimit=500,**c); ts+=[x["title"] for x in r["query"]["allpages"]]
            if "continue" not in r: break
            c={"apcontinue":r["continue"]["apcontinue"]}
        ts=[t for t in ts if t==b or t.startswith(b+"/")]
        if b=="史記": ts=[t for t in ts if re.search(r"/卷0(02|03|04|05|06|14|15|40|43|44|46|47|63|74)$",t)]
        out={}
        for i in range(0,len(ts),40):
            r=api(action="query",prop="revisions",rvprop="content|ids|timestamp",rvslots="main",titles="|".join(ts[i:i+40]))
            for p in r["query"]["pages"].values():
                if "revisions" in p:
                    v=p["revisions"][0]; out[p["title"]]={"revid":v["revid"],"time":v["timestamp"],"text":clean(v["slots"]["main"]["*"])}
        json.dump(out,open(f,"w",encoding="utf-8"),ensure_ascii=False); say("WS",b,"頁",len(ts),"取れた",len(out),"字",sum(len(x["text"]) for x in out.values()))
    except Exception as e: say("WS",b,"だめ",str(e)[:120])
works="T0784 T0602 T0603 T0224 T0474 T0475 T0476 T0235 T0250 T0251 T0262 T0366 T0360 T1564 T1585 T1586 T2007 T2008 T1666 T0099 T2102 T2059 T2145 T0210 T0278 T0374".split()
for w in works:
    f=SP+"cb/%s.json"%w
    if os.path.exists(f): continue
    try:
        m=json.loads(get("https://cbdata.dila.edu.tw/stable/works?work="+w))["results"][0]; time.sleep(1); js=[]
        for j in m["juan_list"].split(","):
            h=json.loads(get("https://cbdata.dila.edu.tw/stable/juans?work=%s&juan=%s"%(w,j)))["results"][0]; time.sleep(1)
            h=re.sub(r"<(?:div|span|a)[^>]*(?:id=['\"](?:cbeta-copyright|back)['\"]|class=['\"](?:noteAnchor|footnote)[^'\"]*['\"])[^>]*>.*?</(?:div|span|a)>","",h,flags=re.S)
            h=re.sub(r"<span class=['\"]lb['\"][^>]*>([^<]*)</span>",r"⟦\1⟧",h); js.append({"juan":j,"text":html.unescape(re.sub(r"<[^>]+>","",h))})
        json.dump({"meta":{k:m.get(k) for k in ("work","title","byline","time_dynasty","time_from","time_to","category","juan")},"juans":js},open(f,"w",encoding="utf-8"),ensure_ascii=False)
        say("CB",w,m["title"],m["byline"],m.get("time_from"),m.get("time_to"),"巻",len(js),"字",sum(len(x["text"]) for x in js))
    except Exception as e: say("CB",w,"だめ",str(e)[:120])
say("終わり")

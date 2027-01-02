# CBETA（仏典の公開データ）の全文検索。語ごとに、年の分かる著作を古い順に並べる。
import urllib.request,urllib.parse,json,time,os,hashlib,sys
H={"User-Agent":"research-reader/1.0 (gentle; 1 req/2s)","Referer":"https://cbetaonline.dila.edu.tw/"}
def get(u,key):
    os.makedirs("cb",exist_ok=True); f=os.path.join("cb",hashlib.md5(key.encode()).hexdigest()+".json")
    if os.path.exists(f): return json.load(open(f,encoding="utf-8"))
    for t in range(4):
        try:
            b=urllib.request.urlopen(urllib.request.Request(u,headers=H),timeout=90).read().decode("utf-8","replace"); d=json.loads(b); break
        except Exception as e:
            d=None; time.sleep(8*(t+1))
    if d is None: raise RuntimeError("cbeta failed "+key)
    json.dump(d,open(f,"w",encoding="utf-8"),ensure_ascii=False); time.sleep(2.2); return d
def search(q):
    out=[]; start=0
    while True:
        d=get("https://cbdata.dila.edu.tw/stable/search?q=%s&rows=500&start=%d"%(urllib.parse.quote(q),start),"s|%s|%d"%(q,start))
        out+=d.get("results",[]); n=d.get("num_found",0)
        start+=500
        if start>=n or start>=2000: break
    return n,out
def works(q):
    n,r=search(q); W={}
    for x in r:
        w=x["work"]; e=W.setdefault(w,dict(work=w,title=x.get("title"),byline=x.get("byline"),dyn=x.get("time_dynasty"),t0=x.get("time_from") or 0,t1=x.get("time_to") or 0,hits=0,canon=x.get("canon")))
        e["hits"]+=x.get("term_hits",0)
    return n,sorted(W.values(),key=lambda e:(e["t1"] if e["t1"] else 99999, e["t0"]))
def kwic(q,work,juan=None):
    u="https://cbdata.dila.edu.tw/stable/search/kwic?q=%s&work=%s&around=24"%(urllib.parse.quote(q),work)+("&juan=%s"%juan if juan else "")
    return get(u,"k|%s|%s|%s"%(q,work,juan))
if __name__=="__main__":
    for q in sys.argv[1:]:
        n,w=works(q); dated=[e for e in w if e["t1"]]
        print("■",q,"｜巻の数",n,"｜著作",len(w),"｜年つき",len(dated))
        for e in dated[:5]: print("    %s〜%s %s %s《%s》%s ×%d"%(e["t0"],e["t1"],e["dyn"],e["work"],e["title"],(e["byline"] or "")[:16],e["hits"]))

# 国立国会図書館 NDL Ngram Viewer の窓口を、間を空けて引く。結果は手元に残す。
import urllib.request,urllib.parse,json,time,os,sys,hashlib
D=os.path.join(os.path.dirname(os.path.abspath(__file__)),"ng")
def ng(k,mt="full",pause=2.0):
    f=os.path.join(D,hashlib.md5((mt+"|"+k).encode()).hexdigest()+".json")
    if os.path.exists(f): return json.load(open(f,encoding="utf-8"))
    u="https://lab.ndl.go.jp/ngramviewer/api/search?keyword="+urllib.parse.quote(urllib.parse.quote(k))+"&materialtype="+mt
    for t in range(3):
        try:
            b=urllib.request.urlopen(urllib.request.Request(u,headers={"User-Agent":"Mozilla/5.0 (research; one request per 2s)"}),timeout=60).read().decode("utf-8","replace"); break
        except Exception as e:
            time.sleep(6); b=None
    if b is None: raise RuntimeError("fetch failed "+k)
    d=json.loads(b); d["_keyword"]=k; d["_mt"]=mt; d["_fetched"]=time.strftime("%Y-%m-%dT%H:%M:%S+09:00")
    json.dump(d,open(f,"w",encoding="utf-8"),ensure_ascii=False); time.sleep(pause); return d
def years(k,mt="full"):
    d=ng(k,mt); out={}
    for it in d.get("list",[]):
        if it.get("ngramkeyword")!=k: continue
        for y,c in json.loads(it["ngramyearjson"]).items():
            out[int(y)]=out.get(int(y),0)+int(c)
    return out
def summ(k,mt="full"):
    y=years(k,mt); z={a:b for a,b in y.items() if a>0}
    if not z: return dict(k=k,total=0)
    ys=sorted(z); first=ys[0]; f5=next((a for a in ys if z[a]>=5),None)
    dec={}
    for a,b in z.items(): dec[a//10*10]=dec.get(a//10*10,0)+b
    return dict(k=k,total=sum(z.values()),unknown=y.get(0,0),first=first,first_n=z[first],first5=f5,last=ys[-1],dec=dict(sorted(dec.items())))
if __name__=="__main__":
    for k in sys.argv[1:]:
        s=summ(k); print(json.dumps(s,ensure_ascii=False))

# 国立国会図書館 次世代デジタルライブラリーの全文検索（本の中の文字を探す）。古い順。
import urllib.request,urllib.parse,json,time,os,hashlib,sys,re
H={"User-Agent":"research-reader/1.0 (gentle; 1 req/3s)"}
def search(k,since=None,until=None,classic=None,size=12,sort="publishyear:asc",field="contentonly"):
    p=[("keyword",k),("searchfield",field),("size",str(size)),("from","0")]
    if sort: p.append(("sort",sort))
    if since is not None and until is not None: p.append(("r-publishyear","%d,%d"%(since,until)))
    if classic is not None: p.append(("fc-isClassic","true" if classic else "false"))
    u="https://lab.ndl.go.jp/dl/api/book/search?"+urllib.parse.urlencode(p)
    os.makedirs("dl",exist_ok=True); f=os.path.join("dl",hashlib.md5(u.encode()).hexdigest()+".json")
    if os.path.exists(f): return json.load(open(f,encoding="utf-8"))
    d=None
    for t in range(4):
        try:
            d=json.loads(urllib.request.urlopen(urllib.request.Request(u,headers=H),timeout=90).read().decode("utf-8","replace")); break
        except Exception as e:
            time.sleep(10*(t+1))
    if d is None: raise RuntimeError("ndl dl failed "+k)
    d["_url"]=u; json.dump(d,open(f,"w",encoding="utf-8"),ensure_ascii=False); time.sleep(3); return d
def show(k,**kw):
    d=search(k,**kw); L=d.get("list",[]); hit=d.get("hit")
    print("■",k,kw,"｜件数",hit)
    for b in L:
        hl=re.sub(r"<[^>]+>","",(b.get("highlights") or [""])[0])[:60].replace("\n"," ")
        print("   %s｜%s %s｜%s｜%s｜id=%s｜…%s"%(b.get("publishyear"),(b.get("title") or "")[:22],(b.get("volume") or "")[:8],(b.get("responsibility") or "")[:16],(b.get("publisher") or "")[:10],b.get("id"),hl))
    return d
if __name__=="__main__":
    show("主客未分",since=1890,until=1912)
    show("主観",since=1868,until=1874,size=8)
    show("一石二鳥",since=1868,until=1916)
    show("四字熟語",since=1868,until=1945)

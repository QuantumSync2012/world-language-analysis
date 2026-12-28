# 国立国会図書館サーチの書誌（OpenSearch）を、書名で引く。間を空ける。
import urllib.request,urllib.parse,re,time,json,os,hashlib,sys
D="ndlcat"; os.makedirs(D,exist_ok=True)
def cat(title,cnt=30,extra=""):
    f=os.path.join(D,hashlib.md5((title+extra).encode()).hexdigest()+".xml")
    if os.path.exists(f): return open(f,encoding="utf-8").read()
    u="https://ndlsearch.ndl.go.jp/api/opensearch?title="+urllib.parse.quote(title)+"&cnt=%d"%cnt+extra
    b=None
    for t in range(5):
        try:
            b=urllib.request.urlopen(urllib.request.Request(u,headers={"User-Agent":"research-reader/1.0 (gentle)"}),timeout=60).read().decode("utf-8","replace"); break
        except Exception as e:
            time.sleep(40*(t+1))
    if b is None: return ""
    open(f,"w",encoding="utf-8").write(b); time.sleep(9); return b
def items(x):
    out=[]
    for it in re.findall(r"<item>(.*?)</item>",x,flags=re.S):
        g=lambda tag:[re.sub(r"<[^>]+>","",m).strip() for m in re.findall(r"<%s[^>]*>(.*?)</%s>"%(tag,tag),it,flags=re.S)]
        out.append(dict(title=g("title")[:1],creator=g("dc:creator")[:2],pub=g("dc:publisher")[:1],date=g("dc:date")[:1]+g("dcterms:issued")[:1],link=g("link")[:1]))
    return out
if __name__=="__main__":
    for t in sys.argv[1:]:
        ex=""
        if "@" in t: t,u=t.split("@"); ex="&until="+u
        x=cat(t,extra=ex); its=items(x); tot=re.search(r"<openSearch:totalResults>(\d+)",x)
        print("##",t,"総数",tot.group(1) if tot else "?")
        its=sorted(its,key=lambda i:(i["date"][0] if i["date"] else "9999"))
        for i in its[:7]: print("   ",(i["date"] or ["?"])[0][:12],"|",(i["title"] or [""])[0][:36],"|",",".join(i["creator"])[:30],"|",(i["pub"] or [""])[0][:18])

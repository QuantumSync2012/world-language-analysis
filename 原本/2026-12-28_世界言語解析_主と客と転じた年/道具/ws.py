# ウィキソース／ウィキペディアを、まとめて・間を空けて取る
import urllib.request,urllib.parse,json,time,os,sys
UA={"User-Agent":"research-reader/1.0 (gentle; batch 40; 4s gap)"}
def api(host,params,pause=4.0):
    params=dict(params,format="json",maxlag="5")
    u="https://%s/w/api.php?%s"%(host,urllib.parse.urlencode(params))
    for t in range(4):
        try:
            b=urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=60).read().decode("utf-8"); d=json.loads(b)
            if "error" in d and d["error"].get("code")=="maxlag": time.sleep(8); continue
            time.sleep(pause); return d
        except Exception as e:
            time.sleep(10*(t+1))
    raise RuntimeError("api failed")
def prefix(host,pfx,limit=500,ns=0):
    out=[]; cont={}
    while True:
        d=api(host,dict(action="query",list="allpages",apprefix=pfx,aplimit=str(limit),apnamespace=str(ns),**cont))
        out+= [p["title"] for p in d["query"]["allpages"]]
        if "continue" in d: cont=d["continue"]
        else: break
    return out
def search(host,q,limit=20):
    d=api(host,dict(action="query",list="search",srsearch=q,srlimit=str(limit)))
    return [(s["title"],s.get("size")) for s in d["query"]["search"]]
def texts(host,titles):
    out={}
    for i in range(0,len(titles),40):
        d=api(host,dict(action="query",prop="revisions",rvprop="content|ids|timestamp",rvslots="main",titles="|".join(titles[i:i+40]),redirects="1"))
        for p in d["query"]["pages"].values():
            if "revisions" in p:
                r=p["revisions"][0]; out[p["title"]]=dict(text=r["slots"]["main"]["*"],revid=r["revid"],ts=r["timestamp"])
            else: out[p["title"]]=None
    return out

import sys,json,re,time
src=open("./corpus.py",encoding="utf-8").read().split("books=[")[0]; exec(src)
def grab(name,ts,raw=False):
    out={}
    for i in range(0,len(ts),40):
        r=api(action="query",prop="revisions",rvprop="content|ids|timestamp",rvslots="main",redirects=1,titles="|".join(ts[i:i+40]))
        for p in r["query"]["pages"].values():
            if "revisions" in p:
                v=p["revisions"][0]; w=v["slots"]["main"]["*"]; out[p["title"]]={"revid":v["revid"],"time":v["timestamp"],"text":clean(w),"raw":w if raw else None}
    json.dump(out,open(SP+"ws/%s.json"%name,"w",encoding="utf-8"),ensure_ascii=False); print(name,len(ts),"→",len(out),"字",sum(len(x["text"]) for x in out.values()),{k:len(v["text"]) for k,v in list(out.items())[:6]},flush=True); return out
grab("老子_傳世",["老子 (匯校版)","道德經 (匯校版)"]); grab("老子_郭店",["老子 (郭店楚簡本)"]); grab("老子_帛書",["老子 (帛書甲本)","老子 (帛書乙本)","老子 (帛書校勘版)"])
grab("楚辭_屈原",["離騷","楚辭/九歌","九歌","天問","楚辭/九章","九章","楚辭/遠遊","楚辭/卜居","漁父","楚辭/漁父","楚辭/九辯","楚辭/招魂"])
grab("史記",["史記/卷%03d"%i for i in (2,3,4,5,6,14,15,40,43,44,46,47,63,67,74,130)])
grab("全唐詩_王維",["全唐詩/卷%d"%i for i in range(125,129)]); grab("全唐詩_李白",["全唐詩/卷%d"%i for i in range(161,186)]); grab("全唐詩_杜甫",["全唐詩/卷%d"%i for i in range(216,235)]); grab("全唐詩_寒山",["全唐詩/卷806"])
g=grab("古詩十九首_目次",["古詩十九首"],True); ns=re.findall(r"\[\[([^\]|#]+)(?:\|[^\]]*)?\]\]·之",list(g.values())[0]["raw"]); grab("古詩十九首",ns)
t=grab("陶淵明集_目次",["陶淵明集/卷一","陶淵明集/卷二","陶淵明集/卷三","陶淵明集/卷四"],True); ls=[]
for x in t.values(): ls+=[m for m in re.findall(r"\[\[([^\]|#]+)",x["raw"]) if not re.match(r"(Category|File|陶淵明集)",m)]
grab("陶淵明詩",list(dict.fromkeys(ls))[:120])

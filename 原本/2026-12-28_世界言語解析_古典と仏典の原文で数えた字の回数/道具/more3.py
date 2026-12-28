src=open("./more2.py",encoding="utf-8").read().split('grab("老子_傳世"')[0]; exec(src)
a=api(action="query",list="allpages",apprefix="郭店",aplimit=30)["query"]["allpages"]; print("郭店:",[x["title"] for x in a])
for who,vols in (("王維",range(125,129)),("李白",range(161,186))):
    r=api(action="query",prop="revisions",rvprop="content",rvslots="main",redirects=1,titles="|".join("全唐詩/卷%d"%i for i in vols)); ls=[]
    for p in r["query"]["pages"].values():
        w=p["revisions"][0]["slots"]["main"]["*"]; ls+=re.findall(r"\{\{:([^{}|]+)\}\}",w)+[m for m in re.findall(r"\[\[([^\]|#]+)",w) if not re.match(r"(Category|File|全唐詩|Author|作者|w:|:)",m)]
    ls=[x.strip() for x in dict.fromkeys(ls)]; print(who,"題",len(ls),ls[:3]); grab("唐詩_"+who,ls)

import runpy,sys,json
import numpy as np
_,pilot,parser,source=sys.argv
sys.argv=[pilot,parser,source]
x=runpy.run_path(pilot)
ev,duration,y,p,start,arms=[x[k] for k in ("ev","duration","y","p","cand","a")]
h=arms["excursion"][0]>p
assert ev.sum()==249
delta=(h==y).astype(int)-(start==y).astype(int)
w=np.where(y,.5/sum(ev&y),.5/sum(ev&~y))
res={}
for k in (0,1):
    m=ev&(duration==k)
    res[k]=dict(n=int(m.sum()),repairs=int((m&(delta>0)).sum()),
                harms=int((m&(delta<0)).sum()), contribution=float((delta[m]*w[m]).sum()))
assert abs(sum(v["contribution"] for v in res.values())-(x["out"]["excursion"]["ba"]-x["out"]["TWIN"]["ba"]))<1e-12
print(json.dumps(res))

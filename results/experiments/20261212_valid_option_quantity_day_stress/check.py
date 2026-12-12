import runpy,sys,json
import numpy as np
_,pilot,*args=sys.argv
sys.argv=[pilot,*args]
a=runpy.run_path(pilot)
idx,days,o,candidate,p,q,base,y,ba=[a[k] for k in ("idx","days","o","candidate","p","q","base","y","ba")]
pol=np.array([candidate.get(v,(None,0,0,0))[2] for v in o])
h=np.where(pol!=0,np.clip(p+pol*np.maximum(abs(q-p),.01),0,1),q)>p
assert abs(ba(h[idx],y[idx])-a["out"]["quantity"]["ba"])<1e-14
def stat(k):
    z=idx[k]
    return dict(n=len(z),points=100*(ba(h[z],y[z])-ba(base[z],y[z])),
        fixed=int(((h[z]==y[z])&(base[z]!=y[z])).sum()),
        harmed=int(((h[z]!=y[z])&(base[z]==y[z])).sum()))
dd=np.unique(days)
res=dict(exclusions={str(d):stat(days!=d) for d in dd},
         single={str(d):stat(days==d) for d in dd},prior2021=stat(days<"2021"))
print(json.dumps(res,sort_keys=True))

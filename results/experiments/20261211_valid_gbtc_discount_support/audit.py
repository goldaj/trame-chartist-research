import sys,runpy,contextlib,io,json
from collections import Counter
import numpy as np
p=sys.argv.pop(1)
with contextlib.redirect_stdout(io.StringIO()):
    z=runpy.run_path(p)
a=np.asarray([u for u in z["panel"] if u[0] is not None])
def tag(x,cut):return (x>cut).astype(int)-(x<cut).astype(int)
out={}
for cut in (0,-.05,-.10,-.15,-.20):
    k=[np.sign(u-cut) for u in a.T]
    r={"n":len(a),"spot_vs_mean":int((k[0]!=k[1]).sum()),"mean_vs_weighted":int((k[1]!=k[2]).sum())}
    for eps in (.005,.01,.02):
        lo=np.min((a[:,1:]+1)/(1+eps)-1,axis=1)
        hi=np.max((a[:,1:]+1)/(1-eps)-1,axis=1)
        r[str(eps)]=dict(below=int((hi<cut).sum()),above=int((lo>cut).sum()),unknown=int(((hi>=cut)&(lo<=cut)).sum()))
    out[str(cut)]=r
print(json.dumps(out))

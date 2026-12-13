"""Load two pinned replays without executing their main entrypoints. Aggregate only."""
from pathlib import Path
import math,json,sys,hashlib,runpy
import numpy as np
def main(older,older_hash,newer,newer_hash,feed,ref):
    for p,s in ((older,older_hash),(newer,newer_hash)):
        assert hashlib.sha256(Path(p).read_bytes()).hexdigest()==s
    a,b=(runpy.run_path(p) for p in (older,newer))
    A=a["read_market"](feed);B=b["read_market"](feed)
    a["verify"](ref,"ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546")
    with np.load(ref,allow_pickle=False) as g:
        k=(g["t"]>=a["B"])&(g["t"]<a["E"])
        t,y,p,c=(g[x][k] for x in ("t","y","prior","cut"))
    assert len(t)==8760
    M=np.zeros((len(t),2),bool)
    for i,T in enumerate(t):
        v=[A.get(T-j*3600) for j in (3,2,1)]
        if all(x is not None for x in v):M[i,0]=a["parse"](v)[1]==3
        v=[B.get(T-j*3600) for j in (2,1)]
        if all(x is not None and all(x) for x in v):M[i,1]=b["parse"](v)[1]==3
    W=((c>p)!=(y==1)); y=y.astype(int)
    wt=.5/np.bincount(y)[y]
    base=float(wt[~W].sum())
    assert M.sum(axis=0).tolist()==[517,724]
    assert M[W].sum(axis=0).tolist()==[235,331]
    inter=M.all(axis=1);union=M.any(axis=1);e=union&W
    repeat=0;last=0
    for z in t[e]:
        if z-last>=10800:repeat+=1; last=int(z)
    maxed=base+float(wt[e].sum())
    out=dict(base=base,support_intersection=int(inter.sum()),support_union=int(union.sum()),error_intersection=int((inter&W).sum()),
        errors_union=int(e.sum()),error_union_by_class=np.bincount(y[e],minlength=2).tolist(),oracle=maxed,
        min_new_perfect=max(0,math.ceil((.6-maxed)/wt.max()-1e-12)),errors_disjoint_3h=repeat)
    print(json.dumps(out,indent=2))
if __name__=="__main__":main(*sys.argv[1:])

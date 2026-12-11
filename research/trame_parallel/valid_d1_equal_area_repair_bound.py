"""Matched historical repair bounds, no fit and no predictions published."""
import json,sys,numpy as np
from hashlib import sha256
from pathlib import Path
from research.token_grammar.h1_trace_lift_collision_d1_1224 import cut,tr,read
def run(path):
    d=np.load(path);t,y,p=(d[k] for k in ("t","y","prior"));y=y.astype(bool);f=Path("input")
    assert len(t)==1826 and t.max()<tr.END and sha256(tr.files(f,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    mt,mx=read("H1",f,tr.H1);want=(t-2*tr.DAY)[:,None]-tr.H1*np.arange(72,-1,-1)
    ix=np.minimum(np.searchsorted(mt,want),len(mt)-1)
    assert (mt[ix]==want).all() and (mx[ix,3]>0).all() and d["valid"].all()
    r=np.diff(np.log(mx[ix,3]),axis=1).reshape(-1,24,3).sum(2)
    v=mx[ix[:,1:],4].reshape(-1,24,3).sum(2)
    s=(r>0).astype(int);v=np.c_[np.zeros(len(s),int),v[:,1:]>v[:,:-1]].astype(int)
    traces=2*s+v
    states={k:np.array([cut(w,k) for w in traces]) for k in ("front","sign","same")}
    primary=states["front"][:,0]>0
    assert primary.sum()==73
    b=d["base"]>p; a=d["cross"]>p
    w=np.where(y,.5/y.sum(),.5/(~y).sum());base=w[b==y].sum(); diff=(a==y).astype(int)-(b==y).astype(int)
    vals={}
    for k,j in states.items():
        m=j[:,0]>0; fix=m&(b!=y)
        same=m&primary&(j==states["front"]).all(1)
        vals[k]=dict(n=int(m.sum()),perfect_repairs=int(fix.sum()),ceiling=float(base+w[fix].sum()),intersection=int((m&primary).sum()),equal_word=int(same.sum()))
    effect={}
    for k,m in (("primary",primary),("outside",~primary)):
        effect[k]=dict(better=int((m&(diff==1)).sum()),worse=int((m&(diff==-1)).sum()),delta_pp=float(100*(w[m]*diff[m]).sum()))
    assert np.isclose(base,.5452056249238236) and sum(x["better"]+x["worse"] for x in effect.values())==177
    return dict(n=len(t),source=tr.SOURCE,reference=float(base),groups=vals,effect=effect)
if __name__=="__main__":print(json.dumps(run(sys.argv[1]),sort_keys=True,indent=2))

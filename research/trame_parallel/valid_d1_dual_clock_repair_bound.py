"""Matched historical repair bounds, no fit and no predictions published."""
import json,sys,numpy as np
from hashlib import sha256
from pathlib import Path
from research.token_grammar.h1_dual_clock_edge_d1_1221 import code,tr,read
def run(path):
    d=np.load(path);t,y,p=(d[k] for k in ("t","y","prior"));y=y.astype(bool);f=Path("input")
    assert len(t)==1826 and t.max()<tr.END and sha256(tr.files(f,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    mt,mx=read("H1",f,tr.H1);want=(t-2*tr.DAY)[:,None]-tr.H1*np.arange(72,-1,-1)
    ix=np.minimum(np.searchsorted(mt,want),len(mt)-1)
    assert (mt[ix]==want).all() and (mx[ix,3]>0).all() and d["valid"].all()
    r=np.diff(np.log(mx[ix,3]),axis=1).reshape(-1,12,6).sum(2)
    v=mx[ix[:,1:],4].reshape(-1,12,6).sum(2)
    c=code(r,v,"raw")[:,0]>0
    q=np.c_[np.zeros(len(r)),np.cumsum(r,axis=1)]
    sr=np.zeros(len(t),bool)
    for k in range(4,13):
        dif=q[:,k-1,None]-q[:,:k-1]
        sr|=(dif*r[:,k-1,None]>0).all(1)&(v[:,:k]>0).all(1)
    assert c.sum()==25 and (sr|~c).all()
    b=d["base"]>p; a=d["cross"]>p
    w=np.where(y,.5/y.sum(),.5/(~y).sum())
    base=w[b==y].sum(); diff=(a==y).astype(int)-(b==y).astype(int)
    vals={}
    for k,m in (("motif",c),("record",sr),("outside",~c)):
        fix=m&(b!=y)
        vals[k]=dict(n=int(m.sum()),perfect_repairs=int(fix.sum()),ceiling=float(base+w[fix].sum()),better=int((m&(diff==1)).sum()),worse=int((m&(diff==-1)).sum()),actual_contribution_pp=float(100*(w[m]*diff[m]).sum()))
    assert np.isclose(base,.5452056249238236) and sum(vals[k]["better"]+vals[k]["worse"] for k in ("motif","outside"))==187
    return dict(n=len(t),source=tr.SOURCE,reference=float(base),groups=vals)
if __name__=="__main__":print(json.dumps(run(sys.argv[1]),sort_keys=True,indent=2))

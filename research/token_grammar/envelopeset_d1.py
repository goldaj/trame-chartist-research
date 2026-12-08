"""D1-453: local extrema witnessed at two resolutions."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.cancelwall_h1 import source
PROTOCOL="e5aa6708832fd64123fb13a3ce0d43f4c12485cb"
def glyph(z):
    x,y,v=z[:,:-2],z[:,1:-1],z[:,2:]
    return ((y>x)&(y>v)).astype(int)-((y<x)&(y<v))
def align(a,b):
    common=(a==b)&(a!=0)
    return np.c_[common.mean(1),(a*b<0).mean(1),((a!=0)&(b==0)).mean(1),
                 ((a==0)&(b!=0)).mean(1),a[:,-1]*common[:,-1]]
def encode(a):
    s=np.round(a[:,:,3]-a[:,:,0],12)
    fast=glyph(s[:,1:15]);slow=glyph(np.round((s[:,:14]+s[:,1:15]+s[:,2:])/3,12))
    x=np.c_[fast.mean(1),fast[:,-1]];y=np.c_[slow.mean(1),slow[:,-1]]
    return x,y,align(fast,slow),align(fast,np.roll(slow,3,axis=1))
def check():
    a=np.zeros((1,16,4));a[0,7,3]=3
    x,y,z,w=encode(a)
    assert z[0,2]==1/12 and not z[0,0]
    t=np.arange(80)*tr.H1;x=np.tile([10.,14.,8.,12.,1.],(80,1));o=t[[55]]
    f,a=source(t,x,o-2*tr.H1);x[54,3]=8;y,b=source(t,x,o-2*tr.H1)
    assert a.all() and b.all();np.testing.assert_equal(f,y)
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.daily_record(Path("."),38);t,y,p,q=(dt[x] for x in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);end=t-tr.DAY-2*tr.H1
    a,ok=source(ht,hx,end);x,y0,z,w=encode(a)
    m=np.c_[x,y0]
    obs=dict(cross=np.c_[m,z],rotate=np.c_[m,w],margins=m,fine=x,slow=y0)
    pred={k:q.copy() for k in ("base",*obs)};adj=np.zeros(len(t),bool);mo=tr.month(t)
    for d in np.unique(mo):
        start=int(d.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.DAY);ev=ok&(mo==d)
        if train.sum()<90 or not ev.any():continue
        adj|=ev
        for kn,x in obs.items():pred[kn][ev]=tr.fit(x,q,y,train,ev)
    assert adj.any() and all(np.array_equal(v[~adj],q[~adj]) for v in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
      differing_alignments=int(np.any(z[adj]!=w[adj],axis=1).sum()),
      mean_roles=z[adj].mean(0).tolist(),
      decisions_vs_margins=int(((pred["cross"]>p)!=(pred["margins"]>p)).sum()),
      pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))

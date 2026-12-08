"""D1-458: two-day textual recurrence with a middle-day interruption."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.cancelwall_h1 import source
PROTOCOL="f661dbea4414da4b3ea8a99325e1b7e97fdefa1f"
def glyph(v):
    o,h,l,c=np.moveaxis(v,-1,0);d=np.maximum(h-l,1e-14)
    b=((c-o)/d).reshape(-1,4,4).sum(2)
    return np.sign(np.round(b,12))
def align(a,b,c):
    pair=(a==c)&(a!=0)
    ret=pair&(b!=a);same=pair&(b==a);opp=pair&(a*b<0)
    return np.c_[ret.mean(1),same.mean(1),opp.mean(1),(ret*a).mean(1),(same*a).mean(1)]
def check():
    a=np.array([[1,1,-1,-1]]);b=np.array([[1,-1,1,-1]])
    assert np.any(align(a,b,a)!=align(a,np.roll(b,1,axis=1),a)) or a.mean()==b.mean()
    c=np.array([[1,1,1,1]]);d=np.array([[1,1,-1,-1]])
    assert d.mean()==np.roll(d,2,axis=1).mean() and np.any(align(a,d,c)!=align(a,np.roll(d,2,axis=1),c))
    t=np.arange(80)*tr.H1;x=np.tile([10.,14.,8.,12.,1.],(80,1));o=t[[55]]
    f,a=source(t,x,o-2*tr.H1);x[54,3]=8;y,b=source(t,x,o-2*tr.H1)
    assert a.all() and b.all();np.testing.assert_equal(f,y)
    keep=t!=t[52];assert not source(t[keep],x[keep],o-2*tr.H1)[1].any()
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.daily_record(Path("."),38);t,y,p,q=(dt[x] for x in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);end=t-tr.DAY-2*tr.H1
    parts=[source(ht,hx,end-j*tr.DAY) for j in range(3)]
    ok=np.logical_and.reduce([x[1] for x in parts]);a,b,c=[glyph(x[0]) for x in parts]
    cur=np.c_[a.mean(1),a[:,-1]]
    m=np.c_[cur,b.mean(1),b[:,-1],c.mean(1),c[:,-1]]
    z=align(a,b,c);w=align(a,np.roll(b,2,axis=1),c)
    obs=dict(cross=np.c_[m,z],rotate=np.c_[m,w],margins=m,today=cur)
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

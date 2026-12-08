"""H1-536: normalized shocks transferring across venue channels."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.s3r_exotic.binance_full import MONTHS,load_month
from research.token_grammar import venuerelay_h1 as vr
PROTOCOL="3da1eec44967ab5656b603e3095e3312e55985e9"
def ranks(x,train):
    out=np.empty_like(x,dtype=float)
    for k in range(x.shape[1]):
        s=np.sort(x[train,k]);c=x[:,k]
        out[:,k]=(np.searchsorted(s,c,side="left")+np.searchsorted(s,c,side="right"))/len(s)-1
    return out
def check():
    vr.check()
    a=np.array([[-2.],[-1.],[-1.],[2.],[10.]])
    train=np.arange(len(a))<4
    np.testing.assert_equal(ranks(a,train),ranks(a**3,train))
    np.testing.assert_equal(ranks(a,train).ravel(),[-.75,0,0,.75,1])
    v=ranks(a,train);a[-1]=0
    np.testing.assert_equal(v[:4],ranks(a,train)[:4])
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.hourly(Path("."),54);t,y,p,q=(dt[x] for x in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1)
    o=t-2*tr.H1;u,ok=tr.take(ht,hx[:,3],o,tr.H1,16)
    pool={};pins={}
    for month in MONTHS:
        info,v=load_month(Path("crossvenue02"),month,False);assert not pool.keys()&v.keys()
        pool.update(v);pins[month]=info
    bt,bc=map(np.asarray,zip(*sorted(pool.items())))
    v,b=tr.take(bt,bc,o,tr.H1,16);ok&=b
    x,y0=vr.scale(u),vr.scale(v);m=np.c_[x.mean(1),y0.mean(1),x.max(1),y0.max(1),np.sign(u[:,8:]).mean(1),np.sign(v[:,8:]).mean(1)]
    z=vr.glyph(x,y0);r=vr.glyph(x,np.roll(y0,3,axis=1))
    obs=dict(cross=np.c_[m,z],raw=np.c_[m,z],rot_rank=np.c_[m,r],rot_raw=np.c_[m,r],margins=m)
    pred={k:q.copy() for k in ("base",*obs)};adj=np.zeros(len(t),bool);mo=tr.month(t)
    for d in np.unique(mo):
        start=int(d.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.H1);ev=ok&(mo==d)
        if train.sum()<720 or not ev.any():continue
        adj|=ev
        for kn,x in obs.items():
            xx=ranks(x,train) if kn in ("cross","rot_rank") else x
            pred[kn][ev]=tr.fit(xx,q,y,train,ev)
    assert adj.any() and all(np.array_equal(v[~adj],q[~adj]) for v in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
      binance_sources=pins,
      representation_sha256=sha256(Path(vr.__file__).read_bytes()).hexdigest(),words_differ_vs_rotate=int(np.any(z[adj]!=r[adj],axis=1).sum()),
      decisions_vs_raw=int(((pred["cross"]>p)!=(pred["raw"]>p)).sum()),
      decisions_vs_rotate=int(((pred["cross"]>p)!=(pred["rot_rank"]>p)).sum()),
      decisions_vs_margins=int(((pred["cross"]>p)!=(pred["margins"]>p)).sum()),
      pooled=summary(t,y,p,pred),support=summary(t[adj],y[adj],p[adj],{k:v[adj] for k,v in pred.items()}))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))

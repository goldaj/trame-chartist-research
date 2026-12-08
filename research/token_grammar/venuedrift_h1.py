"""H1-536: normalized shocks transferring across venue channels."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.s3r_exotic.binance_full import MONTHS,load_month
PROTOCOL="2f3686a06bb5e4f721ae861d8e6a2bf677136cc5"
def shock(v):
    scale=np.maximum(abs(v[:,:8]).mean(1),1e-14)
    x=v[:,8:]
    return np.sign(x)*(abs(x)>scale[:,None])
def carry(a,b):
    s=a[:,:-1]
    return (s*((s*b[:,1:]>0)&(s*b[:,:-1]<=0))).mean(1)
def glyph(a,b):
    return np.c_[carry(a,b),carry(b,a)]
def margins(a,b):
    same=(a*b>0)
    return np.c_[a.mean(1),b.mean(1),(same*a).mean(1),((a!=0)&~same).mean(1),((b!=0)&~same).mean(1)]
def check():
    a=np.array([[1,0,0,-1,0,0,0,0]])
    b=np.array([[0,1,0,-1,-1,0,0,0]])
    assert carry(a,b)[0]==1/7 and carry(b,a)[0]==0
    assert not carry(a,np.zeros_like(a)).any()
    t=np.arange(80)*tr.H1;q=np.exp(np.arange(80)/1000);o=t[[55]]
    x,a=tr.take(t,q,o-tr.H1,tr.H1,16);q[55:]*=9;y,b=tr.take(t,q,o-tr.H1,tr.H1,16)
    assert a.all() and b.all();np.testing.assert_equal(x,y)
    j=t!=t[53];assert not tr.take(t[j],q[j],o-tr.H1,tr.H1,16)[1].any()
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
    x,y0=shock(u),shock(v);m=margins(x,y0)
    z=glyph(x,y0);r=glyph(x,np.roll(y0,3,axis=1));s=glyph(x[:,::-1],y0[:,::-1])
    obs=dict(cross=np.c_[m,z],rotate=np.c_[m,r],reverse=np.c_[m,s],margins=m)
    pred={k:q.copy() for k in ("base",*obs)};adj=np.zeros(len(t),bool);mo=tr.month(t)
    for d in np.unique(mo):
        start=int(d.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.H1);ev=ok&(mo==d)
        if train.sum()<720 or not ev.any():continue
        adj|=ev
        for kn,x in obs.items():pred[kn][ev]=tr.fit(x,q,y,train,ev)
    assert adj.any() and all(np.array_equal(v[~adj],q[~adj]) for v in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
      binance_sources=pins,
      shock_fraction=[float((u[adj]!=0).mean()) for u in (x,y0)],
      words_differ_vs_reverse=int(np.any(z[adj]!=s[adj],axis=1).sum()),
      mean_absolute_transition=[float(abs(u[adj]).mean()) for u in (z,r,s)],
      decisions_vs_margins=int(((pred["cross"]>p)!=(pred["margins"]>p)).sum()),
      pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))

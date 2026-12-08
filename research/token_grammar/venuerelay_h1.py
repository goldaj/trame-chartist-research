"""H1-536: normalized shocks transferring across venue channels."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.s3r_exotic.binance_full import MONTHS,load_month
PROTOCOL="08ab5b74c85f81fbb19bf8628d950551f5f3ab46"
def scale(v):
    return abs(v[:,8:])/np.maximum(abs(v[:,:8]).mean(1),1e-14)[:,None]
def glyph(a,b):
    s=np.sign(b-a)
    same=np.cumprod(s[:,::-1]==s[:,-1,None],axis=1).sum(1)*(s[:,-1]!=0)
    return np.c_[(s>0).mean(1),(s[:,:-1]*s[:,1:]<0).mean(1),(s*np.maximum(a,b)).mean(1),same/8]
def check():
    a=np.array([[1,4,1,4,1,4,1,4]])
    b=np.array([[2,3,2,3,2,3,2,3]])
    r=np.roll(b,3,axis=1);np.testing.assert_equal(np.sort(b,axis=1),np.sort(r,axis=1))
    # Shift into a pattern with paired winners by putting two amplitudes on the same side.
    a[0,0]=2.5
    assert glyph(a,b)[0,1]!=glyph(a,r)[0,1]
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
    x,y0=scale(u),scale(v);m=np.c_[x.mean(1),y0.mean(1),x.max(1),y0.max(1),np.sign(u[:,8:]).mean(1),np.sign(v[:,8:]).mean(1)]
    z=glyph(x,y0);r=glyph(x,np.roll(y0,3,axis=1))
    obs=dict(cross=np.c_[m,z],rotate=np.c_[m,r],margins=m)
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
      words_differ_vs_rotate=int(np.any(z[adj]!=r[adj],axis=1).sum()),
      decisions_vs_rotate=int(((pred["cross"]>p)!=(pred["rotate"]>p)).sum()),
      decisions_vs_margins=int(((pred["cross"]>p)!=(pred["margins"]>p)).sum()),
      pooled=summary(t,y,p,pred),support=summary(t[adj],y[adj],p[adj],{k:v[adj] for k,v in pred.items()}))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))

"""H1-582: closed returns absorbing a cross-venue divergence."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.s3r_exotic.binance_full import MONTHS,load_month
PROTOCOL="cb31b44eb73efa97e316910c60fb24c85bbacdbe"
def glyph(x,th):
    e=x[:,:-1];j=x[:,1:];k=np.c_[x[:,2:],np.zeros(len(x))]
    hot=abs(e)>th[:,None]
    close=hot&(abs(e+j+k)<=abs(e)*.5)
    sd=np.sign(e)
    return np.c_[close.mean(1),(close*sd).mean(1),((hot&~close)*sd).mean(1)]
def check():
    x=np.array([[8,0,-8,0,0,0,0,0]])
    r=np.roll(x,3,axis=1);np.testing.assert_equal(np.sort(x,axis=1),np.sort(r,axis=1))
    v=x[:,[0,1,3,2,4,5,6,7]]
    assert glyph(x,np.array([2]))[0,0]>glyph(v,np.array([2]))[0,0]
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
    h=np.round(u-v,12)
    th=np.maximum(abs(h[:,:8]).mean(1),1e-14)
    x=h[:,8:]; hot=abs(x[:,:-1])>th[:,None]
    m=np.c_[u[:,8:].mean(1),v[:,8:].mean(1),hot.mean(1),np.minimum(abs(x).mean(1)/th,4)]
    z=glyph(x,th);r=glyph(np.roll(x,3,axis=1),th)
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

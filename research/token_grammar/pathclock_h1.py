"""H1-521: transfer a fixed closing-path decoder across two BTC venues."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.s3r_exotic.binance_full import MONTHS,load_month
PROTOCOL="edc441069f6860e08f468ae865c7f0f74d3a8159"
def glyph(r):
    a=abs(r);z=np.maximum(a.sum(1),1e-14)
    s=np.sign(r);p=np.c_[np.zeros(len(r)),np.cumsum(r,axis=1)]
    return np.c_[r.sum(1)/z,(r@np.linspace(-1,1,16))/z,(p[:,-1]-np.median(p,axis=1))/z,
                (s[:,:-1]*s[:,1:]<0).mean(1)]
def fit(a,b,q,y,train,ev):
    x=a[train];mu=x.mean(0);sd=np.maximum(1.,x.std(0));u=(x-mu)/sd
    f=np.linalg.solve(u.T@u/len(u)+.1*np.eye(u.shape[1]),u.T@(y[train]-q[train])/len(u))
    return np.clip(q[ev]+.5*((b[ev]-mu)/sd@f),0,1)
def check():
    a=np.arange(16)[None,:]-2
    np.testing.assert_allclose(glyph(a),glyph(a*3),atol=1e-15)
    assert glyph(a)[0,1]!=glyph(a[:,::-1])[0,1] and not glyph(np.zeros_like(a)).any()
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
    v,b=tr.take(bt,bc,o,tr.H1,16);w,g=tr.take(bt,bc,o-tr.H1,tr.H1,16);ok&=b&g
    x= glyph(u);z=glyph(v);s=glyph(w)
    obs=dict(cross=(x,z),bitstamp=(x,x),binance=(z,z),delay=(x,s))
    pred={k:q.copy() for k in ("base",*obs)};adj=np.zeros(len(t),bool);mo=tr.month(t)
    for d in np.unique(mo):
        start=int(d.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.H1);ev=ok&(mo==d)
        if train.sum()<720 or not ev.any():continue
        adj|=ev
        for kn,(a,b) in obs.items():pred[kn][ev]=fit(a,b,q,y,train,ev)
    assert adj.any() and all(np.array_equal(v[~adj],q[~adj]) for v in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
      binance_sources=pins,mean_absolute_feature_difference=abs(x[adj]-z[adj]).mean(0).tolist(),
      different_decisions_vs_bitstamp=int(((pred["cross"]>p)!=(pred["bitstamp"]>p)).sum()),
      pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))

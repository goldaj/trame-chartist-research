"""H1-785: count-weighted ticket-size versus observed notional flow."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.s3r_exotic.binance_flows import window,load_flows

PROTOCOL="b5dd628fd461bbb889894ce06a064b9d38355e1d"
def ratio(a,b):
    return np.divide(a,b,out=np.zeros_like(a,dtype=float),where=b>0)
def weighted(x,w):
    return ratio((x*w).sum(2),w.sum(2))
def fields(x):
    v,a,n,d=x.reshape(-1,4,4,4).transpose(3,0,1,2)
    f=2*ratio(a,v)-1; s=ratio(v,n)
    mu=weighted(f,n);market=weighted(f,v)
    alt=weighted(f,n*np.roll(s,1,axis=2))
    base=np.c_[market,f.mean(2),ratio(v.sum(2),v.sum((1,2))[:,None]),
        ratio(n.sum(2),n.sum((1,2))[:,None]),d.mean(2)]
    return dict(cross=np.c_[base,market-mu],rotated=np.c_[base,alt-mu],
                time=np.c_[base,market-f.mean(2)],margins=base)
def check():
    v=np.tile([1.,4.,3.,5.],4);n=np.tile([1.,2.,1.,1.],4);f=np.tile([-1.,.5,0.,1.],4)
    x=np.stack([v,v*(f+1)*.5,n,np.ones_like(v)],1)[None]
    a=fields(x);w=n[:4]/n[:4].sum();s=v[:4]/n[:4];m=w@s
    expect=w@((s-m)*(f[:4]-w@f[:4]))/m
    np.testing.assert_allclose(a["cross"][0,20:],expect)
    x1=x.copy();x1[:,:,:2]*=17
    np.testing.assert_allclose(a["cross"],fields(x1)["cross"])
    x1=np.stack([2*n,n*(f+1),n,np.ones_like(v)],1)[None]
    np.testing.assert_allclose(fields(x1)["cross"][0,20:],0,atol=1e-14)
    t=np.arange(100)*tr.H1;d={k:tuple(x[0,i%16]) for i,k in enumerate(t)}
    o=t[[60]]-2*tr.H1;z,m=window(o,d,16);d[t[59]]=(50.,40.,1.,1.)
    z1,m1=window(o,d,16);assert m.all() and m1.all()
    np.testing.assert_equal(fields(z)["cross"],fields(z1)["cross"])
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.hourly(Path("."),54);t,y,p,q=(dt[k] for k in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    end=t-2*tr.H1;tp,pins,invalid=load_flows(Path("crossvenue02"));v,bn=window(end,tp,16)
    ok=bn&((v[:,:,0]>0)&(v[:,:,2]>0)).all(1)
    fs=fields(v[:,::-1,:])
    pred={k:q.copy() for k in ("base",*fs)};adj=np.zeros(len(t),bool);mo=tr.month(t)
    for m in np.unique(mo):
        start=int(m.astype("datetime64[s]").astype(int))
        hist=np.flatnonzero(ok&(t<start-20*tr.H1))[-1440:];ev=ok&(mo==m)
        train=np.zeros(len(t),bool);train[hist]=True
        if train.sum()<720 or not ev.any():continue
        adj|=ev
        for kn,v in fs.items():pred[kn][ev]=tr.fit(v,q,y,train,ev)
    assert adj.any() and all(np.array_equal(w[~adj],q[~adj]) for w in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,binance_pins=pins,binance_invalid_rows=invalid,coverage=int(ok.sum()),adjustable=int(adj.sum()),
      positive_count_coverage=int(ok.sum()), matched_binance_coverage=int(bn.sum()),
      median_absolute_covariance=float(np.median(abs(fs['cross'][adj,20:]))),
      fraction_windows_with_negative_flow_correction=float(np.mean(np.any(fs['cross'][adj,20:]<0,1))),
      changed_vs_cross={k:int(np.sum((w>p)!=(pred["cross"]>p))) for k,w in pred.items()},
      repairs_harms={k:[int(np.sum(((w>p)==y)&((q>p)!=y))),int(np.sum(((w>p)!=y)&((q>p)==y)))] for k,w in pred.items()},pooled=summary(t,y,p,pred),matched=summary(t[adj],y[adj],p[adj],{k:v[adj] for k,v in pred.items()}))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))


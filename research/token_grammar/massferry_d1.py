"""Transport across the last closed intraday clock."""
import argparse,json
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import summary, read
DAY=tr.DAY
PROTOCOL="daeef696dc07152c42d866bfb25c535935ef98b5"

def desc(r,v):
    a=abs(r)
    iv=np.arange(24)/23
    def prob(x):
        z=x.sum(1,keepdims=True)
        return np.divide(x,z,out=np.zeros_like(x),where=z>0)
    d=np.cumsum(prob(v)-prob(a),axis=1)[:,:-1]
    center=prob(v)@iv
    p=np.maximum(r,0); n=np.maximum(-r,0)
    good=(v.sum(1)>0)&(a.sum(1)>0)
    s=np.c_[d.mean(1),abs(d).mean(1),np.where(p.sum(1)>0,(prob(p)@iv)-center,0),
                                     np.where(n.sum(1)>0,(prob(n)@iv)-center,0)]
    return np.where(good[:,None],s,0)

def check():
    tr.check()
    q=np.zeros((1,24));q[0,12]=1
    v=np.zeros_like(q);v[0,0]=1
    a=desc(q,v);b=desc(q,v[:,::-1])
    assert a[0,0]>0 and b[0,0]<0 and np.isclose(a[0,0],a[0,1])
    np.testing.assert_array_equal(a,desc(q*3,v*7))
    np.testing.assert_array_equal(desc(q,v*0),np.zeros((1,4)))

def run(folder,out):
    check()
    assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dat,ref=tr.daily_record(Path("."),38)
    t,y,p,q=(dat[k] for k in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    h,z=read("H1",folder,3600)
    want=t[:,None]-DAY-3600*np.arange(24,-1,-1)
    ix=np.minimum(np.searchsorted(h,want),len(h)-1)
    ok=(h[ix]==want).all(1)
    q0=z[ix]
    rr=np.round(np.log(q0[:,1:,3]/q0[:,:-1,3]),12)
    vv=q0[:,1:,4]
    perm=np.random.default_rng(276).permuted(vv,axis=1)
    obs=dict(uniform=desc(rr,np.ones_like(vv)),cross=desc(rr,vv),shift=desc(rr,perm))
    m=tr.month(t)
    pred={k:q.copy() for k in ("base",*obs)}
    adjust=np.zeros(len(t),bool)
    for k in np.unique(m):
        now=int(k.astype("datetime64[s]").astype(int))
        trn=ok&(t<now-20*DAY)
        ev=ok&(m==k)
        if trn.sum()<90 or not ev.any(): continue
        adjust|=ev
        for key,z in obs.items(): pred[key][ev]=tr.fit(z,q,y,trn,ev)
    assert adjust.any() and all(np.array_equal(z[~adjust],q[~adjust]) for z in pred.values())
    r=dict(protocol=PROTOCOL,zero_volume_share=float(np.count_nonzero(vv[ok]==0)/vv[ok].size),implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
           h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adjust.sum()),
           pooled=summary(t,y,p,pred),matched=summary(t[adjust],y[adjust],p[adjust],{k:z[adjust] for k,z in pred.items()}))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(r,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adjust,**pred)
    print(json.dumps(r["pooled"]))
if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--out",type=Path,required=True)
    p.add_argument("--data",type=Path,default=Path("input"))
    a=p.parse_args()
    run(a.data,a.out)

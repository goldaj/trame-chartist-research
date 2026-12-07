"""Paired hourly venue leadership token observed at the day boundary."""
import argparse,json
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import summary
from research.token_grammar.tropical_d1 import norm
from research.s3r_exotic.binance_full import MONTHS,load_month
DAY=tr.DAY
PROTOCOL="14a5e80b449567e034ac7d38cd74b41d3ee7da22"

def desc(x,y):
    a,b=norm(x),norm(y)
    sa,sb=np.sign(a),np.sign(b)
    def cos(u,v):
        z=np.sqrt((u*u).sum(1)*(v*v).sum(1))
        return np.divide((u*v).sum(1),z,out=np.zeros(len(u)),where=z>0)
    d=np.abs(a).sum(1)+np.abs(b).sum(1)
    return np.c_[(sa*sb).mean(1),.5*(sb[:,:-1]*sa[:,1:]-sa[:,:-1]*sb[:,1:]).mean(1),
           .5*(cos(b[:,:-1],a[:,1:])-cos(a[:,:-1],b[:,1:])),
           np.divide(np.abs(a-b).sum(1),d,out=np.zeros(len(a)),where=d>0)]

def check():
    tr.check()
    q=np.zeros((1,24));q[0,10]=1
    r=np.roll(q,1,axis=1)
    a=desc(r,q);b=desc(q,r)
    assert a[0,1]>0 and a[0,2]>0
    np.testing.assert_array_equal(a[:,1:3],-b[:,1:3])
    np.testing.assert_array_equal(a,desc(r*3,q*8))

def run(folder,out):
    check()
    assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dat,ref=tr.daily_record(Path("."),38)
    t,y,p,q=(dat[k] for k in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    ht,hp,_=tr.read("H1",folder)
    bs,ok=tr.take(ht+3600,hp,t-DAY,3600,24)
    bn={}
    sources={}
    for m in MONTHS:
        info,v=load_month(Path("crossvenue02"),m,False)
        assert not bn.keys()&v.keys()
        bn.update(v)
        sources[m]=info["sha256"]
    h=np.array(sorted(bn))
    p1=np.array([bn[k] for k in h])
    z,zz=tr.take(h,p1,t-DAY,3600,24)
    old,oo=tr.take(h,p1,t-2*DAY,3600,24)
    ok&=zz&oo
    obs=dict(cross=desc(bs,z),shift=desc(bs,np.roll(z,6,axis=1)),delay=desc(bs,old))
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
    r=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
           binance_sources=sources,h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adjust.sum()),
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

"""Network-pressure path grammar using delayed archive coverage."""
import argparse,json
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import summary
from research.s3r_d1.blockclock import native
from research.s3r_d1.blockpulse_d1_176 import NET_PIN
DAY=tr.DAY
PROTOCOL="06f86728585270d9a28a4db34da85abd89c510c5"

def desc(a,b):
    def rel(x):
        d=np.abs(x).sum(1,keepdims=True)
        return np.divide(x,d,out=np.zeros_like(x),where=d>0)
    x,y=rel(a),rel(b)
    return np.c_[x.sum(1),y.sum(1),(np.sign(x)*np.sign(y)).mean(1),
                 np.maximum(0,np.minimum(x,y)).sum(1)]

def data(o,s):
    t=o[:,None]-np.arange(8,1,-1)*DAY
    z=np.array([[s.get(j,(np.nan,)*3) for j in row] for row in t])[:,:,1:]
    ok=np.isfinite(z).all(axis=(1,2))&(z>0).all(axis=(1,2))
    r=np.round(np.diff(np.log(np.where(ok[:,None,None],z,1.)),axis=1),12)
    return r[:,:,0],r[:,:,1],ok

def check():
    tr.check()
    v=np.array([[1.,-1.,-1.,1.,1.,-1.]])
    a,b=desc(v,v),desc(v,v[:,[0,3,4,1,2,5]])
    np.testing.assert_allclose(a[:,:2],b[:,:2],atol=1e-14)
    assert a[0,2]>b[0,2] and a[0,3]>b[0,3]
    o=np.array([30*DAY])
    t={i*DAY:[i,i+1,i+2] for i in range(31)}
    a,b,ok=data(o,t)
    assert ok.all()
    t[29*DAY]=[10,40,90]
    np.testing.assert_array_equal(a,data(o,t)[0])

def run(folder,out):
    check()
    assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dat,ref=tr.daily_record(Path("."),38)
    t,y,p,q=(dat[k] for k in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    info,s=native(Path("network_sources"),False)
    assert info["sha256"]==NET_PIN
    a,b,ok=data(t-DAY,s)
    c,e,v=data(t-8*DAY,s)
    ok&=v
    obs=dict(cross=desc(a,b),shift=desc(a,b[:,[0,3,4,1,2,5]]),delay=desc(c,e))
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
           network_sha256=NET_PIN,h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adjust.sum()),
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

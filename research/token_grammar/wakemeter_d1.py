"""Forecast-bias token from already resolved out-of-fold predictions."""
import argparse,json
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import summary
DAY=tr.DAY
PROTOCOL="ff79ef8e12557c00da8f5d777f084c60e15ba590"

def encode(t,y,p,q):
    back=np.arange(56,0,-1)
    idx=np.arange(len(t))[:,None]-back
    ix=np.maximum(idx,0)
    ok=(idx>=0).all(1)&(t[:,None]-t[ix]==DAY*back).all(1)
    e=(y-q)[ix]
    up=(q>p)[ix]
    def features(e,up):
        return np.column_stack([np.mean(e[:,-w:]*(up[:,-w:]==side),axis=1)
                                for w in (7,28) for side in (True,False)])
    return dict(cross=features(e[:,28:],up[:,28:]),
                unsigned=features(np.abs(e[:,28:]),up[:,28:]),
                shift=features(e[:,:28],up[:,:28])),ok

def check():
    tr.check()
    t=np.arange(100)*DAY
    y=np.zeros(100)
    p=np.full(100,.5)
    q=np.full(100,.25)
    y[55]=1
    a,ok=encode(t,y,p,q)
    assert not ok[:56].any() and ok[56:].all()
    assert a["cross"][56,1]>a["shift"][56,1]
    y[56:]=1
    b,_=encode(t,y,p,q)
    for k in a:
        np.testing.assert_array_equal(a[k][:57],b[k][:57])
    ix=np.arange(100)!=53
    assert not encode(t[ix],y[ix],p[ix],q[ix])[1].any()

def run(folder,out):
    check()
    assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dat,ref=tr.daily_record(Path("."),38)
    t,y,p,q=(dat[k] for k in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    obs,ok=encode(t,y,p,q)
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

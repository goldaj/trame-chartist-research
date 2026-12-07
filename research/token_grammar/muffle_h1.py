"""Gap/body partition of each candle, D1-262."""
import argparse,json
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import summary, read
DAY=tr.DAY
from research.token_grammar.muffle_d1 import encode, check as dcheck
PROTOCOL="456a97a0cb6a23032973da6cee9d86f338809036"

def slots(h,t):
    want=t[:,None]-3600-120-60*np.arange(23,-1,-1)
    ix=np.clip(np.searchsorted(h,want),0,len(h)-1)
    return ix,(h[ix]==want).all(1)

def check():
    dcheck()
    h=np.arange(1,100)*60
    t=np.array([7200])
    ix,ok=slots(h,t)
    assert ok.all() and h[ix[0,-1]]==3480 and h[ix[0,0]]==2100
    assert not slots(h[h!=2160],t)[1].any()

def run(folder,manifest,out):
    check()
    assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dat,ref=tr.hourly(Path("."),54)
    t,y,p,q=(dat[k] for k in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    pins=tr.validate_minute_sources(folder,manifest)
    h,z=read("M1",folder,60)
    ix,ok=slots(h,t)
    obs=encode(z[ix])
    m=tr.month(t)
    pred={k:q.copy() for k in ("base",*obs)}
    adjust=np.zeros(len(t),bool)
    for k in np.unique(m):
        now=int(k.astype("datetime64[s]").astype(int))
        trn=ok&(t<now-20*3600)
        ev=ok&(m==k)
        if trn.sum()<720 or not ev.any(): continue
        adjust|=ev
        for key,z in obs.items(): pred[key][ev]=tr.fit(z,q,y,trn,ev)
    assert adjust.any() and all(np.array_equal(z[~adjust],q[~adjust]) for z in pred.values())
    r=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
           m1_sha256=pins,h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adjust.sum()),
           pooled=summary(t,y,p,pred),matched=summary(t[adjust],y[adjust],p[adjust],{k:z[adjust] for k,z in pred.items()}))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(r,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adjust,**pred)
    print(json.dumps(r["pooled"]))
if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--out",type=Path,required=True)
    p.add_argument("--data",type=Path,default=Path("input"))
    p.add_argument("--manifest",type=Path,default=Path("input-manifest.json"))
    a=p.parse_args()
    run(a.data,a.manifest,a.out)

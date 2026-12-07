"""Causal turn of relative settled ETH and BTC funding."""
import argparse,json
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import summary
from research.s3r_exotic.carrywedge_h1_245 import source, STEP, PIN, BTC_PIN
PROTOCOL="bb5f9fced6f39e6e17541d55f341afe78ea0b65c"

def glyph(x):
    s=np.sign(x)
    last=s[:,-1]
    run=np.cumprod(s[:,::-1]==last[:,None],axis=1).sum(1)/9
    return np.c_[last,(s[:,1:]*s[:,:-1]<0).mean(1),run*(last!=0),
                 (s[:,-3:]>0).mean(1)-(s[:,:6]>0).mean(1)]

def encode(o,btc,eth):
    end=(o-2*tr.H1)//STEP*STEP
    want=end[:,None]-np.arange(11,-1,-1)*STEP
    def mapvalues(data):
        return np.array([[data.get(int(t),np.nan) for t in row] for row in want])
    b,e=mapvalues(btc),mapvalues(eth)
    ok=(np.isfinite(b)&np.isfinite(e)).all(1)
    b,e=(np.where(ok[:,None],v,0.) for v in (b,e))
    return dict(cross=glyph(e[:,3:]-b[:,3:]),shift=glyph(e[:,:9]-b[:,:9]),
                btc=glyph(b[:,3:]),eth=glyph(e[:,3:])),ok

def check():
    tr.check()
    ts=np.arange(100)*STEP
    b=dict.fromkeys(ts,0.)
    e=dict.fromkeys(ts,1.)
    o=np.array([ts[35]+2*tr.H1])
    a,ok=encode(o,b,e)
    assert ok.all()
    np.testing.assert_array_equal(a['cross'],[[1.,0.,1.,0.]])
    e[ts[36]]=-1.
    np.testing.assert_array_equal(encode(o,b,e)[0]['cross'],a['cross'])
    e[ts[35]]=-1.
    np.testing.assert_allclose(encode(o,b,e)[0]['cross'],[[-1.,.125,1/9,-1/3]])
    assert encode(o-tr.H1,b,e)[0]['cross'][0,0]==1
    del e[ts[35]]
    assert not encode(o,b,e)[1].any()

def run(folder,out):
    check()
    assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dat,ref=tr.daily_record(Path("."),38)
    t,y,p,q=(dat[k] for k in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    obs,ok=encode(t-tr.DAY,*source(Path(".")))
    m=tr.month(t)
    pred={k:q.copy() for k in ("base",*obs)}
    adjust=np.zeros(len(t),bool)
    for k in np.unique(m):
        now=int(k.astype("datetime64[s]").astype(int))
        trn=ok&(t<now-20*tr.DAY)
        ev=ok&(m==k)
        if trn.sum()<90 or not ev.any(): continue
        adjust|=ev
        for key,z in obs.items(): pred[key][ev]=tr.fit(z,q,y,trn,ev)
    assert adjust.any() and all(np.array_equal(z[~adjust],q[~adjust]) for z in pred.values())
    r=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
           h1_sha256=tr.SOURCE,eth_pin=PIN,btc_pin=BTC_PIN,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adjust.sum()),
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

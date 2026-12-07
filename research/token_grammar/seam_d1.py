"""Gap/body partition of each candle, D1-262."""
import argparse,json
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import summary, read
DAY=tr.DAY
PROTOCOL="fc93e73416d82eafb5e9412366ccc5049c85bca3"

def seam(z):
    p=z[:,:,3]
    o=z[:,1:,0]
    return np.round(np.log(o/p[:,:-1]),12),np.round(np.log(p[:,1:]/o),12)

def desc(a,b):
    s=np.abs(a).sum(1)
    other=np.abs(b).sum(1)
    f=lambda n,d: np.divide(n,d,out=np.zeros_like(n),where=d>0)
    return np.c_[f(a.sum(1),s),f(s,s+other),(np.sign(a)*np.sign(b)).mean(1),f(a[:,-6:].sum(1),s)]

def check():
    tr.check()
    q=np.ones((1,25,5))*10
    x,y=seam(q)
    q[0,4,0]=11
    a,b=seam(q)
    np.testing.assert_array_equal(x+y,a+b)
    assert not np.array_equal(desc(x,y),desc(a,b))
    for u,v in zip((a,b),seam(q*101)):
        np.testing.assert_array_equal(u,v)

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
    a,b=seam(z[ix])
    masked=a[ok]
    perm=np.random.default_rng(262).permuted(a,axis=1)
    obs=dict(body=desc(b,a),cross=desc(a,b),shift=desc(perm,b))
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
    r=dict(protocol=PROTOCOL,seam_nonzero_fraction=float((masked!=0).mean()),implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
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

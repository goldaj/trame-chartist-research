"""Temporal precedence from paired rank contrasts."""
import argparse,json
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import summary
from research.token_grammar.tropical_d1 import norm,margins,PERM
DAY=tr.DAY
PROTOCOL="9863e0fe9a9215a4afbd3f1043e83145e2eb0794"

I,J=np.triu_indices(24,k=1)

def rankfall(x):
    a,b=x[:,I],x[:,J]
    both=a*b<0
    return np.c_[np.sign(b-a).mean(1),np.sign(abs(b)-abs(a)).mean(1),
                 (np.sign(b-a)*both).mean(1),both.mean(1)]

def check():
    tr.check()
    u=np.arange(-12,12)[None,:]
    v=u[:,::-1]
    a,b=rankfall(u),rankfall(v)
    np.testing.assert_array_equal(margins(u),margins(v))
    np.testing.assert_array_equal(a[:,:3],-b[:,:3])
    np.testing.assert_array_equal(a[:,3],b[:,3])
    np.testing.assert_array_equal(rankfall(u),rankfall(17*u))

def run(folder,out):
    check()
    assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dat,ref=tr.daily_record(Path("."),38)
    t,y,p,q=(dat[k] for k in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    ht,hp,_=tr.read("H1",folder)
    a,ok=tr.take(ht+3600,hp,t-DAY,3600,24)
    a=norm(a)
    obs=dict(margins=margins(a),cross=rankfall(a),shift=rankfall(a[:,PERM]))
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

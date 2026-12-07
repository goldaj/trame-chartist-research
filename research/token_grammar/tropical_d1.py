"""Max-plus impulse token with a block-order placebo, D1-256."""
import argparse,json
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import summary
DAY=tr.DAY
PROTOCOL="0843a5eb14c4c178c8529b688025338b09c1e393"
START,END=np.triu_indices(25,k=1)
PERM=np.r_[0:6,12:18,6:12,18:24]

def norm(x):
    m=np.abs(x).mean(1,keepdims=True)
    return np.divide(x,m,out=np.zeros_like(x),where=m>0)

def tropical(x):
    p=np.c_[np.zeros(len(x)),np.cumsum(x,axis=1)]
    s=p[:,END]-p[:,START]
    lengths=END-START
    obs=[]
    for d in (1,-1):
        a=np.round(d*s-.5*lengths,12)
        i=a.argmax(1)
        v=np.maximum(a[np.arange(len(x)),i],0)
        obs.extend((v/24,np.where(v>0,lengths[i]/24,0)))
    return np.column_stack(obs)

def margins(x):
    return np.c_[np.maximum(x,0).mean(1),np.maximum(-x,0).mean(1),(x>0).mean(1),(x<0).mean(1)]

def check():
    tr.check()
    a=np.r_[np.ones(12),-np.ones(12)][None,:]
    b=np.tile([1,-1],12)[None,:]
    np.testing.assert_array_equal(margins(a),margins(b))
    assert tropical(a)[0,1]==.5 and tropical(b)[0,1]==1/24
    np.testing.assert_array_equal(tropical(norm(a)),tropical(norm(a*5)))
    np.testing.assert_array_equal(margins(a),margins(a[:,PERM]))
    np.testing.assert_array_equal(tropical(np.zeros((1,24))),np.zeros((1,4)))

def run(folder,out):
    check()
    assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dat,ref=tr.daily_record(Path("."),38)
    t,y,p,q=(dat[k] for k in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    ht,hp,_=tr.read("H1",folder)
    a,ok=tr.take(ht+3600,hp,t-DAY,3600,24)
    a=norm(a)
    obs=dict(margins=margins(a),cross=tropical(a),shift=tropical(a[:,PERM]))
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

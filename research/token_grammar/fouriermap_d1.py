"""Nonlinear random basis versus linear features at the same clock."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read, summary

PROTOCOL="959b9ce3128eeddd8c138cd9b18756e0905e210b"
W=np.random.default_rng(20261207).normal(size=(24,12)).T
S=np.sqrt(12)

def reps(x, train):
    z=(x-x[train].mean(0))/np.maximum(.1,x[train].std(0))
    u=z@W
    h=u[:,:12]
    return dict(direct=z,linear=u/S,cross=np.c_[np.cos(h),np.sin(h)]/S)

def encode(t,p,o):
    xx=[tr.take(t,p,o,tr.H1,k) for k in (6,24,168)]
    return np.concatenate([tr.glyph(x) for x,_ in xx],axis=1),np.logical_and.reduce([k for _,k in xx])

def check():
    tr.check()
    v=np.arange(48,dtype=float).reshape(4,12)
    train=np.arange(4)<2
    old=reps(v,train)
    v[2:]*=9
    new=reps(v,train)
    for k in old: np.testing.assert_array_equal(old[k][train],new[k][train])
    assert old["cross"].shape==old["linear"].shape==(4,24)
    np.testing.assert_allclose((old["cross"]**2).sum(1),1)
    t=np.arange(180)*tr.H1; p=100*np.exp(np.sin(np.arange(180))*.001); o=np.array([170*tr.H1])
    x,ok=encode(t,p,o)
    p[t>o[0]]*=7
    np.testing.assert_array_equal(encode(t,p*13,o)[0],x)
    assert ok.all() and not encode(t[1::2],p[1::2],o)[1].any()

def main(out):
    check()
    folder=Path("input")
    assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.daily_record(Path("."),38)
    t,y,p,q=(dt[k] for k in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1)
    x,ok=encode(ht,hx[:,3],t-tr.DAY)
    m=tr.month(t); pred={k:q.copy() for k in ("base","direct","linear","cross")}; adj=np.zeros(len(t),bool)
    for d in np.unique(m):
        now=int(d.astype("datetime64[s]").astype(int))
        train=ok&(t<now-20*tr.DAY); ev=ok&(m==d)
        if train.sum()<90 or not ev.any(): continue
        adj|=ev
        for key,z in reps(x,train).items(): pred[key][ev]=tr.fit(z,q,y,train,ev)
    assert adj.any() and all(np.array_equal(z[~adj],q[~adj]) for z in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
                h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
                pooled=summary(t,y,p,pred),matched=summary(t[adj],y[adj],p[adj],{k:z[adj] for k,z in pred.items()}))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
    print(json.dumps(result["pooled"]))
if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--out",type=Path,required=True)
    main(p.parse_args().out)

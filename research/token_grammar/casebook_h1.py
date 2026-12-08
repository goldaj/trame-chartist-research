"""Chronological categorical correction from three candle contexts."""
from hashlib import sha256
from pathlib import Path
import json
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.priceecho_h1 import source,check as check_source
from research.token_grammar.wickchoir import read,summary
P="418cf0c7b0dc90749a0cabd82041d8110a10c231"
def symbols(a):
    o,h,l,c=np.moveaxis(a,-1,0)
    trend=np.sign(np.sign(np.round((c-o)[:,-4:],12)).sum(1)).astype(int)
    wick=np.sign(np.round(np.minimum(o,c)-l-(h-np.maximum(o,c)),12)).astype(int)
    zone=(c[:,-1]>h[:,-2]+1e-12).astype(int)-(c[:,-1]<l[:,-2]-1e-12).astype(int)
    return trend+1,wick[:,-1]+1,zone+1,wick[:,-3]+1
def combine(a,b,c):return 9*a+3*b+c
def correction(code,y,q,train,ev):
    n=np.bincount(code[train],minlength=27)
    z=(y-q)[train];s=np.bincount(code[train],weights=z,minlength=27)
    good=n[code[ev]]>=100
    raw=np.where(n>=100,s/np.maximum(n,1)-z.mean(),0.)
    return .5*raw[code[ev]],good
def check():
    check_source()
    a=np.log(np.tile([10.,14.,9.,11.],(1,16,1)))
    np.testing.assert_equal(symbols(a),([2],[0],[1],[0]))
    np.testing.assert_equal(symbols(a+5),symbols(a))
    a[0,-1]=np.log([10.,15.,9.,15.])
    assert symbols(a)[2][0]==2
    assert len({combine(a,b,c) for a in range(3) for b in range(3) for c in range(3)})==27
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.hourly(Path("."),54);t,y,p,q=(dt[k] for k in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);a,ok=source(ht,hx,t-tr.H1)
    g,w,z,u=symbols(a)
    codes=dict(cross=(combine(g,w,z),),lagged=(combine(g,u,z),),margins=(g,w,z))
    pred={k:q.copy() for k in ("base",*codes)}
    mo=tr.month(t);adj=np.zeros(len(t),bool);covered={k:0 for k in codes}
    for m in np.unique(mo):
        start=int(m.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.H1);ev=ok&(mo==m)
        if train.sum()<720 or not ev.any():continue
        adj|=ev
        for kn,parts in codes.items():
            dw,good=zip(*(correction(x,y,q,train,ev) for x in parts))
            covered[kn]+=int(np.logical_and.reduce(good).sum())
            pred[kn][ev]=np.clip(q[ev]+np.mean(dw,axis=0),0,1)
    assert adj.any() and all(np.array_equal(v[~adj],q[~adj]) for v in pred.values())
    result=dict(protocol=P,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
      supported=covered,observed_full_states=len(np.unique(codes["cross"][0][adj])),pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))

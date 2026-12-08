"""D1-441: counterfactual stability of two clause types."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.cancelwall_h1 import source
PROTOCOL="0428f1a43d97ab2a7f4f8caf8da7e5032fb95dc0"
def clauses(c,smooth):
    vals=[]
    for a,b in [(9,12),(3,9)]:
        start=np.median(c[:,a-2:a+1],axis=1) if smooth else c[:,a]
        x=np.sign(np.round(c[:,b]-start,12)).astype(int)
        y=np.sign(np.round(c[:,15]-c[:,b],12)).astype(int)
        vals.append((x+1)*3+y+1)
    return np.stack(vals,axis=1)
def hot(letter):
    return np.eye(9)[letter].reshape(len(letter),18)
def token(raw,bits):
    h=hot(raw)
    return np.c_[h,bits,h*np.repeat(bits,9,axis=1)]
def check():
    c=np.zeros((1,16));c[0,9]=3;c[0,12]=1;c[0,15]=2
    raw,sm=clauses(c,False),clauses(c,True)
    np.testing.assert_equal(raw==sm,[[False,True]])
    assert not np.array_equal(token(raw,raw==sm),token(raw,[[True,False]]))
    t=np.arange(80)*tr.H1;x=np.tile([10.,14.,8.,12.,1.],(80,1));o=t[[55]]
    f,a=source(t,x,o-2*tr.H1);x[54,3]=8;y,b=source(t,x,o-2*tr.H1)
    assert a.all() and b.all();np.testing.assert_equal(clauses(f[:,:,3],True),clauses(y[:,:,3],True))
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.daily_record(Path("."),38);t,y,p,q=(dt[x] for x in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);end=t-tr.DAY-2*tr.H1
    a,ok=source(ht,hx,end);b,lagok=source(ht,hx,end-tr.DAY);ok &= lagok
    raw,sm=clauses(a[:,:,3],False),clauses(a[:,:,3],True)
    bits=raw==sm;lag=clauses(b[:,:,3],False)==clauses(b[:,:,3],True)
    obs=dict(cross=token(raw,bits),lag=token(raw,lag),letters=hot(raw),bits=bits.astype(float),median=hot(sm))
    pred={k:q.copy() for k in ("base",*obs)};adj=np.zeros(len(t),bool);mo=tr.month(t)
    for d in np.unique(mo):
        start=int(d.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.DAY);ev=ok&(mo==d)
        if train.sum()<90 or not ev.any():continue
        adj|=ev
        for kn,x in obs.items():pred[kn][ev]=tr.fit(x,q,y,train,ev)
    assert adj.any() and all(np.array_equal(v[~adj],q[~adj]) for v in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
      stability=bits[adj].mean(0).tolist(),lag_stability=lag[adj].mean(0).tolist(),
      masks_differ=int(np.any(bits[adj]!=lag[adj],axis=1).sum()),
      decisions_vs_letters=int(((pred["cross"]>p)!=(pred["letters"]>p)).sum()),
      pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))

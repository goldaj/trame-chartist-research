"""H1-735: joint rarity with marginals held fixed."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.cancelwall_h1 import source
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.typedstack_d1 import word
PROTOCOL="8a0346ab7c9f346595b386bb7f162de9a5d60791"
def table(a,b):
    v=np.bincount(a*27+b,minlength=729).reshape(27,27)+1/27
    return v/v.sum()
def arms(a,b,lex):
    v=table(a[lex],b[lex])
    r=table(a[lex],np.roll(b[lex],37))
    np.testing.assert_allclose(v.sum(0),r.sum(0),atol=1e-14)
    np.testing.assert_allclose(v.sum(1),r.sum(1),atol=1e-14)
    i=np.outer(v.sum(1),v.sum(0))
    return dict(cross=v,independent=i,rotated=r)
def fields(x):
    w=word(x);g=w.reshape(-1,2,4,4)
    m=np.c_[g.mean(3).reshape(-1,8),abs(g).mean(3).reshape(-1,8)]
    return ((w[:,:,-3:]+1)@np.array([9,3,1])).astype(int),w[:,0,-3:].sum(1),m
def check():
    a=np.tile([0,1],90);p=arms(a,a,np.ones(len(a),bool))
    assert p["cross"][0,0]>p["independent"][0,0]>p["rotated"][0,0]
    t=np.arange(80)*tr.H1;x=np.tile([10.,14.,8.,12.,1.],(80,1))
    o=t[[55]]-2*tr.H1;f,a=source(t,x,o);g=x.copy();g[54:,:4]*=10;g,b=source(t,g,o)
    assert a.all() and b.all()
    for u,v in zip(fields(f),fields(g)):np.testing.assert_equal(u,v)
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.hourly(Path("."),54);t,y,p,q=(dt[k] for k in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);end=t-2*tr.H1
    x,ok=source(ht,hx,end);ab,s,m=fields(x);a,b=ab.T
    pred={k:q.copy() for k in ("base","cross","independent","rotated","margins")}
    adj=np.zeros(len(t),bool);mo=tr.month(t);bits={k:0. for k in ("cross","independent","rotated")}
    for mth in np.unique(mo):
        start=int(mth.astype("datetime64[s]").astype(int))
        history=np.flatnonzero(ok&(t<start-20*tr.H1))[-1440:];ev=ok&(mo==mth)
        if len(history)<720 or not ev.any():continue
        cut=len(history)//2;lex=history[:cut];train=np.zeros(len(t),bool);train[history[cut:]]=True
        assert t[lex[-1]]<t[train].min()<t[ev].min()
        adj|=ev
        pred["margins"][ev]=tr.fit(m,q,y,train,ev)
        for k,r in arms(a,b,lex).items():
            f=-np.log2(r[a,b]);bits[k]+=float(f[ev].sum())
            pred[k][ev]=tr.fit(np.c_[m,f,f*s],q,y,train,ev)
    assert adj.any() and all(np.array_equal(w[~adj],q[~adj]) for w in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
            mean_bits_per_pair={k:v/adj.sum() for k,v in bits.items()},
      repairs_harms={k:[int(np.sum(((w>p)==y)&((q>p)!=y))),int(np.sum(((w>p)!=y)&((q>p)==y)))] for k,w in pred.items()},pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))


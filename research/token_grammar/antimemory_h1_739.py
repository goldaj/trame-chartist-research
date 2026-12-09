"""H1-739: contrast analogues of a typed word with its mirror."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.cancelwall_h1 import source
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.typedstack_d1 import word
PROTOCOL="7a5c4df11d4456d7703e3b43873f3cbfa6efd372"
def fields(x):
    return ((word(x)[:,:,-2:].reshape(-1,4)+1)@np.array([27,9,3,1])).astype(int)
def phase(t):
    return ((t-tr.H1)//(6*tr.H1))%4
def predictions(tab,a,g):
    v=tab[g,a];same=tab[g,80-a];wick=tab[g,a//9*9+8-a%9]
    return dict(cross=(v-same)/2,no_mirror=v,wick_mirror=(v-wick)/2,mirror_only=-same)
def train(a,g,y,q):
    ix=g*81+a
    return (np.bincount(ix,weights=y-q,minlength=324)/
            (np.bincount(ix,minlength=324)+16)).reshape(4,81)
def check():
    a=np.arange(81);g=np.zeros(81,dtype=int);tab=np.tile(a/100,(4,1))
    u=predictions(tab,a,g);v=predictions(tab,80-a,g)
    np.testing.assert_array_equal(u["cross"],-v["cross"])
    assert np.any(u["cross"]!=u["wick_mirror"])
    np.testing.assert_array_equal(phase(np.array([1,6,7,24,25])*tr.H1),[0,0,1,3,0])
    t=np.arange(80)*tr.H1;x=np.tile([10.,14.,8.,12.,1.],(80,1))
    o=t[[55]]-2*tr.H1;f,a=source(t,x,o);g=x.copy();g[54:,:4]*=10;g,b=source(t,g,o)
    assert a.all() and b.all();np.testing.assert_equal(fields(f),fields(g))
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.hourly(Path("."),54);t,y,p,q=(dt[k] for k in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);end=t-2*tr.H1
    x,ok=source(ht,hx,end);a=fields(x);g=phase(t)
    keys=("cross","no_mirror","wick_mirror","mirror_only")
    pred={k:q.copy() for k in ("base",*keys)}
    adj=np.zeros(len(t),bool);mo=tr.month(t);support=np.zeros((len(t),2),int)
    for m in np.unique(mo):
        start=int(m.astype("datetime64[s]").astype(int))
        history=np.flatnonzero(ok&(t<start-20*tr.H1))[-1440:];ev=ok&(mo==m)
        if len(history)<720 or not ev.any():continue
        tab=train(a[history],g[history],y[history],q[history])
        counts=np.bincount(g[history]*81+a[history],minlength=324).reshape(4,81)
        adj|=ev;support[ev]=np.c_[counts[g[ev],a[ev]],counts[g[ev],80-a[ev]]]
        for k,r in predictions(tab,a[ev],g[ev]).items():
            pred[k][ev]=np.clip(q[ev]+.5*r,0,1)
    assert adj.any() and all(np.array_equal(w[~adj],q[~adj]) for w in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
            median_cell_occurrences=np.median(support[adj],axis=0).tolist(),fraction_both_present=float(np.all(support[adj]>0,axis=1).mean()),
      repairs_harms={k:[int(np.sum(((w>p)==y)&((q>p)!=y))),int(np.sum(((w>p)!=y)&((q>p)==y)))] for k,w in pred.items()},pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))


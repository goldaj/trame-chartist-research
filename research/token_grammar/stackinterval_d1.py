"""D1-598: interval-valued typed syntax without invented order."""
from collections import defaultdict
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.cancelwall_h1 import source
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.typedstack_d1 import word,parse
from research.token_grammar.stackambiguity_d1 import brute
PROTOCOL="ee179305075b9cd964de135b2b8d277568744ac0"
def dist(b,w):
    states={():1}
    def cut(st,v):
        return st[:-1] if v and st and st[-1]==v else st
    for x,y in zip(b,w):
        after=defaultdict(int)
        for stack,n in states.items():
            first=cut(stack,y)
            after[first+(x,) if x else first]+=n
            after[cut(stack+(x,) if x else stack,y)]+=n
        states=after
    z=np.zeros(len(b)+1,dtype=np.int64)
    opened=np.count_nonzero(b)
    for s,n in states.items():z[opened-len(s)]+=n
    assert z.sum()==2**len(b)
    return z
def pack(b,w):
    c=dist(b,w);vals=np.flatnonzero(c)
    lo,hi=vals[[0,-1]]
    i,j=sorted((len(parse(b,w)[0]),len(parse(b,w,opfirst=True)[0])))
    x=np.arange(len(c));avg=float(x@c/c.sum())
    sd=float(np.sqrt(((x-avg)**2)@c/c.sum()))
    return [(lo+hi)/32,(hi-lo)/16,(i+j)/32,(j-i)/16,avg/16,2*sd/16]
def check():
    from itertools import product
    for a in list(product((-1,0,1),repeat=6))[::9]:
        x,y=a[:3],a[3:]
        c=dist(x,y);v=np.flatnonzero(c)
        assert tuple(v[[0,-1]])==brute(x,y)
    np.testing.assert_equal(dist([1],[1]),[1,1])
    t=np.arange(80)*tr.H1;x=np.tile([10.,14.,8.,12.,1.],(80,1))
    o=t[[55]]-2*tr.H1;f,a=source(t,x,o);g=x.copy();g[54:,:4]*=10;g,b=source(t,g,o)
    assert a.all() and b.all();np.testing.assert_equal(word(f),word(g))
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.daily_record(Path("."),38);t,y,p,q=(dt[k] for k in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);x,ok=source(ht,hx,t-tr.DAY-2*tr.H1);b,z=word(x).transpose(1,0,2)
    f=np.c_[b.mean(1),abs(b).mean(1),b[:,-4:].mean(1),abs(b[:,-4:]).mean(1),
            z.mean(1),abs(z).mean(1),z[:,-4:].mean(1),abs(z[:,-4:]).mean(1)]
    d=np.array([pack(v,w) for v,w in zip(b,z)])
    fs=dict(cross=np.c_[f,d[:,:2]],uniform=np.c_[f,d[:,2:4]],coin=np.c_[f,d[:,4:]],
            center=np.c_[f,d[:,0]],margins=f)
    pred={k:q.copy() for k in ("base",*fs)};adj=np.zeros(len(t),bool);mo=tr.month(t)
    for m in np.unique(mo):
        start=int(m.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.DAY);ev=ok&(mo==m)
        if train.sum()<90 or not ev.any():continue
        adj|=ev
        for kn,v in fs.items():pred[kn][ev]=tr.fit(v,q,y,train,ev)
    assert adj.any() and all(np.array_equal(w[~adj],q[~adj]) for w in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
      changed_from_cross={k:int(((w>p)!=(pred["cross"]>p)).sum()) for k,w in pred.items() if k!="cross"},pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))

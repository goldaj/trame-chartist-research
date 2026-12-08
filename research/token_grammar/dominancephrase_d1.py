"""D1-600: strict dominance parses and matched past-only controls."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.cancelwall_h1 import source
from research.token_grammar.wickchoir import read,summary
PROTOCOL="836cd6ee80be23f4a21fe61cda46c03711bdd93c"
def word(x):
    op,hi,lo,cl=x.transpose(2,0,1)
    body=np.round(cl-op,12); span=np.round(hi-lo,12)
    wick=np.round(hi-np.maximum(op,cl)-np.minimum(op,cl)+lo,12)
    def quant(v):
        r=np.divide(np.abs(v),span,out=np.zeros_like(v),where=span>0)
        return (np.sign(v)*(1+np.searchsorted([.15,.40,.70],r,side="right"))).astype(int)
    return quant(body),quant(wick)
def parse(seq,fixed=False):
    stack=[];closed=[];rem=[]
    for i,x in enumerate(seq):
        if fixed and i and i%4==0:
            rem.extend(stack);stack=[]
        if x==0:continue
        while stack and abs(stack[-1][1])<abs(x):
            j,s=stack.pop();closed.append((j,i,s,x))
        stack.append((i,x))
    return closed,rem+stack
def pack(seq,fixed=False):
    c,o=parse(seq,fixed)
    return np.array([len(c),sum(np.sign(e[3]) for e in c),sum(np.sign(e[2]*e[3]) for e in c),
                     sum(np.sign(x) for _,x in o)])/16
def check():
    a=[1,-2,3,3,0,-1];b=[3,3,-2,1,0,-1]
    assert sorted(a)==sorted(b) and not np.array_equal(pack(a),pack(b))
    assert parse([1,-1])[0]==[]
    for fixed in (False,True):
        full=parse(a,fixed)[0]
        for k in range(len(a)+1):assert parse(a[:k],fixed)[0]==[e for e in full if e[1]<k]
    t=np.arange(80)*tr.H1;x=np.tile([10.,14.,8.,12.,1.],(80,1))
    o=t[[55]]-2*tr.H1;f,a=source(t,x,o);g=x.copy();g[54:,:4]*=10;g,b=source(t,g,o)
    assert a.all() and b.all();np.testing.assert_equal(word(f),word(g))
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.daily_record(Path("."),38);t,y,p,q=(dt[k] for k in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);x,ok=source(ht,hx,t-tr.DAY-2*tr.H1);b,z=word(x)
    f=np.c_[b.mean(1),abs(b).mean(1),b[:,-4:].mean(1),abs(b[:,-4:]).mean(1),
            z.mean(1),abs(z).mean(1),z[:,-4:].mean(1),abs(z[:,-4:]).mean(1)]
    d=np.array([pack(v) for v in b])
    rotated=np.array([pack(v) for v in np.roll(b,8,axis=1)])
    fixed=np.array([pack(v,True) for v in b])
    fs=dict(cross=np.c_[f,d],rotation=np.c_[f,rotated],fixed=np.c_[f,fixed],margins=f)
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
      feature_rows_changed={k:int(np.any(v!=d,axis=1).sum()) for k,v in (("rotation",rotated),("fixed",fixed))},
      repairs_harms={k:[int(np.sum((w>p)==y) - np.sum(((w>p)==y)&((q>p)==y))),
                         int(np.sum((q>p)==y) - np.sum(((w>p)==y)&((q>p)==y)))] for k,w in pred.items()},
      changed_from_cross={k:int(((w>p)!=(pred["cross"]>p)).sum()) for k,w in pred.items() if k!="cross"},pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))

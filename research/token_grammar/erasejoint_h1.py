"""H1-774: fragility of repeated typed bigrams under erasure."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.cancelwall_h1 import source
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.typedstack_d1 import word

PROTOCOL="bf2f1be3b05a7fc6c8ee282e26b017de7514e91a"
def tally(w):
    bg=(w[:,:,:-1]+1)*3+w[:,:,1:]+1
    counts=[]; loss=np.zeros(w.shape,dtype=np.int8)
    for symbol in range(9):
        occ=bg==symbol
        n=occ.sum(2,keepdims=True)
        counts.append(n[:,:,0]/15)
        erased=np.zeros(w.shape,dtype=np.int8)
        erased[:,:,:-1]+=occ;erased[:,:,1:]+=occ
        loss+=(n>=2)&(n-erased<2)
    return np.concatenate(counts,axis=1),loss
def arms(w):
    base,e=tally(w)
    f=e.reshape(-1,2,2,8)
    m=np.c_[base,f.mean(3).reshape(-1,4),(f>0).mean(3).reshape(-1,4)]
    def overlap(e0,e1):return (e0*e1).reshape(-1,2,8).mean(2)
    return dict(cross=np.c_[m,overlap(e[:,0],e[:,1])],rotated=np.c_[m,overlap(e[:,0],np.roll(e[:,1],5,1))],
        separate=m,fields=base)
def check():
    w=np.ones((1,2,16),dtype=int);w[0,0,:4]=[-1,-1,-1,0]
    _,e=tally(w);assert (e[0,0,:4]==[1,1,1,0]).all() and (e[0,1]==0).all()
    # Enumerate with the two touching edges removed, not with joined neighbors.
    for i in range(16):
        for lane in range(2):
            z=w[0,lane]; pairs=list(zip(z[:-1],z[1:])); tail=[p for j,p in enumerate(pairs) if j not in (i-1,i)]
            assert e[0,lane,i]==sum(pairs.count(p)>=2 and tail.count(p)<2 for p in set(pairs))
    a=arms(w);np.testing.assert_equal(a["cross"][:,:26],a["rotated"][:,:26])
    t=np.arange(100)*tr.H1;x=np.tile([10.,14.,8.,12.,1.],(100,1))
    o=t[[60]]-2*tr.H1;f,g=source(t,x,o);x[59:,:4]*=10;ff,gg=source(t,x,o)
    assert g.all() and gg.all()
    for k,v in arms(word(f)).items():np.testing.assert_equal(v,arms(word(ff))[k])
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.hourly(Path("."),54);t,y,p,q=(dt[k] for k in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);x,ok=source(ht,hx,t-2*tr.H1)
    choices=arms(word(x).astype(int))
    pred={k:q.copy() for k in ("base",*choices)}
    adj=np.zeros(len(t),bool);mo=tr.month(t)
    for m in np.unique(mo):
        start=int(m.astype("datetime64[s]").astype(int))
        hist=np.flatnonzero(ok&(t<start-20*tr.H1))[-1440:];ev=ok&(mo==m)
        if len(hist)<720 or not ev.any():continue
        train=np.zeros(len(t),bool);train[hist]=True;adj|=ev
        assert t[train].max()<t[ev].min()
        for k,v in choices.items():pred[k][ev]=tr.fit(v,q,y,train,ev)
    assert adj.any() and all(np.array_equal(w[~adj],q[~adj]) for w in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
      relative_change={k:float(np.mean(np.any(v[adj,26:]!=choices["cross"][adj,26:],axis=1))) for k,v in choices.items() if k in ("rotated",)},
      changed_vs_cross={k:int(np.sum((w>p)!=(pred["cross"]>p))) for k,w in pred.items()}, repairs_harms={k:[int(np.sum(((w>p)==y)&((q>p)!=y))),int(np.sum(((w>p)!=y)&((q>p)==y)))] for k,w in pred.items()},pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))



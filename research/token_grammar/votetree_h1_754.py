"""Sign contraction vs flat vote in the same typed clause (H1-754)."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.cancelwall_h1 import source
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.typedstack_d1 import word
PROTOCOL="f4998c2c8c30ee54bbdd775f24798062807e4a64"
def tree(w):
    for _ in range(3):w=np.sign(w[...,::2]+w[...,1::2])
    return w[...,0]
def arms(w):
    v=w.reshape(-1,2,2,8);flat=np.sign(v.sum(3));real=tree(v)
    displaced=tree(v[..., [0,4,1,5,2,6,3,7]])
    g=np.c_[v.mean(3).reshape(-1,4),abs(v).mean(3).reshape(-1,4)]
    def add(u):return np.c_[g,u.reshape(-1,4)]
    return dict(cross=add(real-flat),displaced=add(displaced-flat),flat=add(flat),tree=add(real),fields=g),real,flat
def check():
    w=np.zeros((2,2,16),dtype=int)
    w[0,0,:8]=[1,1,-1,0,0,0,0,0]
    w[1,0,:8]=[1,-1,1,0,0,0,0,0]
    a,b,c=arms(w)
    np.testing.assert_equal(a["fields"][0],a["fields"][1]);assert b[0,0,0]==0 and b[1,0,0]==1
    t=np.arange(100)*tr.H1;x=np.tile([10.,14.,8.,12.,1.],(100,1))
    o=t[[60]]-2*tr.H1;f,g=source(t,x,o);x[59:,:4]*=10;ff,gg=source(t,x,o)
    assert g.all() and gg.all()
    np.testing.assert_equal(word(f),word(ff))
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.hourly(Path("."),54);t,y,p,q=(dt[k] for k in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);x,ok=source(ht,hx,t-2*tr.H1);w=word(x)
    choices,treepoint,flatpoint=arms(w)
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
      changed_origins=float(np.mean(np.any(treepoint[adj]!=flatpoint[adj],axis=(1,2)))),
      changed_fields=float(np.mean(treepoint[adj]!=flatpoint[adj])),opposed_fields=float(np.mean(treepoint[adj]*flatpoint[adj]==-1)),
      repairs_harms={k:[int(np.sum(((w>p)==y)&((q>p)!=y))),int(np.sum(((w>p)!=y)&((q>p)==y)))] for k,w in pred.items()},pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))


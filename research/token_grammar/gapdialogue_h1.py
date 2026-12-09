"""H1-734: gap-tolerant alignment of typed symbols."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.cancelwall_h1 import source
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.typedstack_d1 import word
PROTOCOL="6aab6e7bd3d595a5cbf62eb8118fc3f0d3ec75ae"
def runs(a):
    prev=np.zeros(a.shape[0],dtype=a.dtype)
    z=np.zeros_like(a)
    for i in range(a.shape[1]):
        k=a[:,i]
        z[:,i]=np.where(k!=prev,k,0)
        prev=np.where(k!=0,k,prev)
    return z
def lcs(a,b):
    v=np.zeros((b.shape[1]+1,a.shape[0]),np.int8)
    for i in range(a.shape[1]):
        d=v[0].copy()
        for j in range(1,len(v)):
            old=v[j].copy()
            v[j]=np.maximum(np.maximum(v[j-1],old),d+((a[:,i]!=0)&(a[:,i]==b[:,j-1])))
            d=old
    return v[-1]/a.shape[1]
def synchronous(a,b):
    return ((a==b)&(a!=0)).mean(1)
def fields(x):
    w=word(x);a,b=w[:,0],w[:,1]
    chunks=w.reshape(-1,2,4,4)
    m=np.c_[chunks.mean(3).reshape(-1,8),abs(chunks).mean(3).reshape(-1,8)]
    r,s=runs(a),runs(b);d=b[:,::-1]
    return dict(cross=np.c_[m,lcs(a,b),lcs(r,s)],reverse=np.c_[m,lcs(a,d),lcs(r,runs(d))],
                synchronous=np.c_[m,synchronous(a,b),synchronous(r,s)],margins=m)
def check():
    a=np.array([[1,-1,0,0],[1,-1,0,0]])
    b=np.array([[0,0,1,-1],[0,0,-1,1]])
    np.testing.assert_equal(synchronous(a,b),[0,0])
    np.testing.assert_equal(lcs(a,b),[.5,.25])
    np.testing.assert_equal(runs(np.array([[1,0,1,-1,-1]])),[[1,0,0,-1,0]])
    t=np.arange(80)*tr.H1;x=np.tile([10.,14.,8.,12.,1.],(80,1))
    o=t[[55]]-2*tr.H1;f,a=source(t,x,o);g=x.copy();g[54:,:4]*=10;g,b=source(t,g,o)
    assert a.all() and b.all();np.testing.assert_equal(fields(f),fields(g))
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.hourly(Path("."),54);t,y,p,q=(dt[k] for k in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);end=t-2*tr.H1
    x,ok=source(ht,hx,end);fs=fields(x)
    pred={k:q.copy() for k in ("base",*fs)};adj=np.zeros(len(t),bool);mo=tr.month(t)
    for m in np.unique(mo):
        start=int(m.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.H1);ev=ok&(mo==m)
        if train.sum()<720 or not ev.any():continue
        adj|=ev
        for kn,v in fs.items():pred[kn][ev]=tr.fit(v,q,y,train,ev)
    assert adj.any() and all(np.array_equal(w[~adj],q[~adj]) for w in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
            feature_rows_changed={k:int(np.any(v[adj,16:]!=fs["cross"][adj,16:],axis=1).sum()) for k,v in fs.items() if k not in ("cross","margins")},
      repairs_harms={k:[int(np.sum(((w>p)==y)&((q>p)!=y))),int(np.sum(((w>p)!=y)&((q>p)==y)))] for k,w in pred.items()},pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))


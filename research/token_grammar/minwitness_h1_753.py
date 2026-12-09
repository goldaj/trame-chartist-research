"""Shortest persistent suffix certificate of a typed phrase (H1-753)."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.cancelwall_h1 import source
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.typedstack_d1 import word
PROTOCOL="f96bf45cd06521ed1e4c7fbf37f475aa5610b894"
def certificate(w):
    lens=np.arange(1,17)
    m=np.cumsum(w[:,:,::-1],2)/lens
    a=np.cumsum(abs(w[:,:,::-1]),2)/lens
    s=(m>.25).astype(int)-(m<-.25).astype(int)
    diff=np.any(s!=s[:,:,-1:],axis=1)
    n=np.max(np.where(diff,lens,0),axis=1)
    rows=np.arange(len(w))
    g=np.c_[s[:,:,-1],m[:,:,-1],a[:,:,-1]]
    def descriptor(i):
        return np.c_[(i+1)/16,m[rows,:,i],a[rows,:,i]]
    return g,descriptor(n),descriptor(np.full(len(w),7)),n+1,np.argmax(~diff,axis=1)+1
def check():
    w=np.zeros((2,2,16),dtype=int)
    w[0,0,:4]=1;w[1,0,-4:]=1
    g,_,_,n,_=certificate(w);np.testing.assert_equal(g[0],g[1]);assert n[0]==1 and n[1]==16
    t=np.arange(100)*tr.H1;x=np.tile([10.,14.,8.,12.,1.],(100,1))
    o=t[[60]]-2*tr.H1;f,g=source(t,x,o);x[59:,:4]*=10;ff,gg=source(t,x,o)
    assert g.all() and gg.all()
    for a,b in zip(certificate(word(f)),certificate(word(ff))):np.testing.assert_equal(a,b)
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.hourly(Path("."),54);t,y,p,q=(dt[k] for k in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);x,ok=source(ht,hx,t-2*tr.H1);w=word(x)
    g,a,b,n,early=certificate(w);grot,c,_,_,_=certificate(np.roll(w,8,2))
    np.testing.assert_allclose(g,grot,rtol=0,atol=1e-14)
    arms=dict(cross=np.c_[g,a],numeric=np.c_[g,n/16,np.zeros((len(t),4))],fixed=np.c_[g,b],rotate=np.c_[g,c],fields=g)
    pred={k:q.copy() for k in ("base",*arms)}
    adj=np.zeros(len(t),bool);mo=tr.month(t)
    for m in np.unique(mo):
        start=int(m.astype("datetime64[s]").astype(int))
        hist=np.flatnonzero(ok&(t<start-20*tr.H1))[-1440:];ev=ok&(mo==m)
        if len(hist)<720 or not ev.any():continue
        train=np.zeros(len(t),bool);train[hist]=True;adj|=ev
        assert t[train].max()<t[ev].min()
        for k,v in arms.items():pred[k][ev]=tr.fit(v,q,y,train,ev)
    assert adj.any() and all(np.array_equal(w[~adj],q[~adj]) for w in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
      median_length=float(np.median(n[adj])),other_than_8=float(np.mean(n[adj]!=8)),accidental=float(np.mean(n[adj]>early[adj])),
      repairs_harms={k:[int(np.sum(((w>p)==y)&((q>p)!=y))),int(np.sum(((w>p)!=y)&((q>p)==y)))] for k,w in pred.items()},pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))

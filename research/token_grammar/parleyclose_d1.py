"""D1-638: agreement-driven open, conflict-driven close."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.cancelwall_h1 import source
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.typedstack_d1 import word
PROTOCOL="72f70cb378b035bd8eea8c5643243002de9bf5fb"
def cut(b,k):
    n=b.shape[1];r=np.arange(n)
    synth=(b==k)&(b!=0)
    opens=np.c_[np.zeros(len(b),bool),synth[:,:-1]&synth[:,1:]&(b[:,:-1]==b[:,1:])]
    i=np.where(opens,r,n).min(1)
    closes=(b*k==-1)&(r>i[:,None])
    j=np.where(closes,r,n).min(1)
    return i,j
def pack(b,k,i,j):
    n=b.shape[1];r=np.arange(n)
    started=i<n;ended=j<n
    live=(r>=i[:,None])&(r<=j[:,None]);tail=r>j[:,None]
    cum=lambda a,m:(a*m).sum(1)/np.maximum(1,m.sum(1))
    s=b[np.arange(len(b)),np.minimum(i,n-1)]*started
    return np.c_[started,ended,live.mean(1),s,cum(b,live),cum(k,live),cum(b,tail),cum(k,tail)]
def fields(x):
    b,k=word(x).transpose(1,0,2)
    m=np.c_[b.mean(1),abs(b).mean(1),b[:,-4:].mean(1),abs(b[:,-4:]).mean(1),
            k.mean(1),abs(k).mean(1),k[:,-4:].mean(1),abs(k[:,-4:]).mean(1)]
    f=dict(cross=np.c_[m,pack(b,k,*cut(b,k))],inverse=np.c_[m,pack(b,k,*cut(b,-k))],
          fixed=np.c_[m,pack(b,k,np.full(len(b),3),np.full(len(b),10))],margins=m)
    return f
def check():
    b=np.array([[0,1,1,1,1,-1],[0,1,1,0,0,0],[0,1,0,1,0,1]])
    k=np.array([[0,1,1,0,-1,-1],[0,1,1,0,0,0],[0,1,0,1,0,1]])
    i,j=cut(b,k);np.testing.assert_equal(i,[2,2,6]);np.testing.assert_equal(j,[4,6,6])
    pp=pack(b,k,i,j);np.testing.assert_equal(pp[:,:3],[[1,1,3/6],[1,0,4/6],[0,0,0]])
    t=np.arange(80)*tr.H1;x=np.tile([10.,14.,8.,12.,1.],(80,1))
    o=t[[55]]-2*tr.H1;f,a=source(t,x,o);g=x.copy();g[54:,:4]*=10;g,b=source(t,g,o)
    assert a.all() and b.all();np.testing.assert_equal(fields(f),fields(g))
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.daily_record(Path("."),38);t,y,p,q=(dt[k] for k in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);end=t-tr.DAY-2*tr.H1
    x,ok=source(ht,hx,end);fs=fields(x)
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
            opened=int(fs['cross'][adj,8].sum()), closed=int(fs['cross'][adj,9].sum()), feature_rows_changed={k:int(np.any(v[adj,8:]!=fs["cross"][adj,8:],axis=1).sum()) for k,v in fs.items() if k not in ("cross","margins")},
      repairs_harms={k:[int(np.sum(((w>p)==y)&((q>p)!=y))),int(np.sum(((w>p)!=y)&((q>p)==y)))] for k,w in pred.items()},pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))


"""H1-787: causal label-free grammar prototypes."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.cancelwall_h1 import source
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.typedstack_d1 import word

PROTOCOL="43b31d68e1a010ebc0e8dba6b9b65364d2edacb0"
def select(w,k):
    vote=np.stack([(w==i).sum(0) for i in (-1,0,1)],0).argmax(0)-1
    dist=np.count_nonzero(w!=vote, axis=1)
    first=int(np.argmin(dist));index=[first]
    best=np.count_nonzero(w!=w[first],axis=1)
    for _ in range(1,k):
        score=best.copy();score[index]=-1
        j=int(np.argmax(score));index.append(j)
        best=np.minimum(best,np.count_nonzero(w!=w[j],axis=1))
    return np.array(index)
def dist(w,c):
    return np.count_nonzero(w[:,None,:]!=c[None,:,:],axis=2)/w.shape[1]
def tokens(w,raw,ntrain):
    base=np.c_[raw.mean(3).reshape(-1,4),abs(raw).mean(3).reshape(-1,4)]
    wt=w[:ntrain];s=select(wt,32);d=dist(w,wt[s]);ret={"margins":base};audit={}
    for k in (8,32):
        x=d[:,:k];a=x.argmin(1)
        spaced=wt[np.linspace(0,len(wt)-1,k).round().astype(int)]
        ctrl=dist(w,spaced)
        su="" if k==32 else "_8"
        ret["cross"+su]=np.c_[base,x]
        ret["hard"+su]=np.c_[base,np.eye(k)[a]]
        ret["spaced"+su]=np.c_[base,ctrl]
        audit[str(k)]=[int(np.unique(a[ntrain:]).size),float(x[ntrain:].min(1).mean()),
                       float(ctrl[ntrain:].min(1).mean())]
    return ret,audit
def check():
    w=np.tile(np.array([[0,0],[1,1],[-1,-1],[0,1]]),(8,1))
    np.testing.assert_equal(select(w,2),select(w,4)[:2])
    np.testing.assert_equal(select(np.zeros((12,4),int),4),np.arange(4))
    t=np.arange(100)*tr.H1;x=np.tile([10.,14.,8.,12.,1.],(100,1))
    o=t[[60]]-2*tr.H1;f,g=source(t,x,o);x[59:,:4]*=10;ff,gg=source(t,x,o)
    assert g.all() and gg.all()
    np.testing.assert_equal(word(f),word(ff))
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.hourly(Path("."),54);t,y,p,q=(dt[k] for k in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);x,ok=source(ht,hx,t-2*tr.H1)
    box=word(x).astype(np.int8).reshape(-1,2,2,8);flat=box.reshape(-1,32)
    pred={k:q.copy() for k in ('base','cross','hard','spaced','cross_8','hard_8','spaced_8','margins')};audits=[]
    adj=np.zeros(len(t),bool);mo=tr.month(t)
    for m in np.unique(mo):
        start=int(m.astype("datetime64[s]").astype(int))
        hist=np.flatnonzero(ok&(t<start-20*tr.H1))[-1440:];ev=ok&(mo==m)
        if len(hist)<720 or not ev.any():continue
        train=np.zeros(len(t),bool);train[hist]=True;adj|=ev
        assert t[train].max()<t[ev].min()
        ix=np.r_[hist,np.flatnonzero(ev)];ms=np.arange(len(ix))<len(hist)
        feats,aud=tokens(flat[ix],box[ix],len(hist));audits.append(aud)
        for k,v in feats.items():pred[k][ev]=tr.fit(v,q[ix],y[ix],ms,~ms)
    assert adj.any() and all(np.array_equal(w[~adj],q[~adj]) for w in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
      prototype_diagnostics={k:np.array([a[k] for a in audits]).mean(0).tolist() for k in ('8','32')},
      changed_vs_cross={k:int(np.sum((v>p)!=(pred['cross']>p))) for k,v in pred.items()},
      repairs_harms={k:[int(np.sum(((w>p)==y)&((q>p)!=y))),int(np.sum(((w>p)!=y)&((q>p)==y)))] for k,w in pred.items()},pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))



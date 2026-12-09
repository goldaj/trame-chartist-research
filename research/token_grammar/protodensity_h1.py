"""H1-788: reduce label-free quantization loss with two medoid passes."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.cancelwall_h1 import source
from research.token_grammar.protospread_h1 import select,dist
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.typedstack_d1 import word

PROTOCOL="2b6e657e55b281cde5e456ba08eaacf88c4b1792"
def improve(w,initial):
    centers=initial.copy()
    for _ in range(2):
        before=dist(w,w[centers]);a=before.argmin(1)
        for j in range(len(centers)):
            ix=np.flatnonzero(a==j)
            if not len(ix):continue
            u=w[ix];count=np.stack([(u==z).sum(0) for z in (-1,0,1)],1)
            match=count[np.arange(w.shape[1])[None],u+1].sum(1)
            centers[j]=ix[match.argmax()]
        assert dist(w,w[centers]).min(1).mean()<=before.min(1).mean()+1e-14
    return centers
def tokens(w,raw,ntrain):
    base=np.c_[raw.mean(3).reshape(-1,4),abs(raw).mean(3).reshape(-1,4)]
    wt=w[:ntrain];s=select(wt,32);init=dist(w,wt[s]);ret={"margins":base};audit={}
    for k in (8,32):
        x=init[:,:k];c=improve(wt,s[:k]);d=dist(w,wt[c]);a=d.argmin(1)
        spaced=wt[np.linspace(0,len(wt)-1,k).round().astype(int)];ctrl=dist(w,spaced)
        su="" if k==32 else "_8"
        ret["cross"+su]=np.c_[base,d]
        ret["initial"+su]=np.c_[base,x]
        ret["spaced"+su]=np.c_[base,ctrl]
        audit[str(k)]=[int(np.unique(a[ntrain:]).size),float(d[ntrain:].min(1).mean()),
                       float(x[ntrain:].min(1).mean()),float(ctrl[ntrain:].min(1).mean()),
                       float(d[:ntrain].min(1).mean()),float(x[:ntrain].min(1).mean())]
    return ret,audit
def check():
    w=np.tile(np.array([[0,0],[1,1],[-1,-1],[0,1]]),(8,1))
    w=np.r_[w, np.zeros((40,2),int)]
    idx=np.array([1,2])
    a=improve(w,idx)
    assert dist(w,w[a]).min(1).mean()<dist(w,w[idx]).min(1).mean()
    z=np.r_[w,np.ones((25,2),int)]
    np.testing.assert_equal(a,improve(z[:len(w)],idx))
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.hourly(Path("."),54);t,y,p,q=(dt[k] for k in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);x,ok=source(ht,hx,t-2*tr.H1)
    box=word(x).astype(np.int8).reshape(-1,2,2,8);flat=box.reshape(-1,32)
    pred={k:q.copy() for k in ('base','cross','initial','spaced','cross_8','initial_8','spaced_8','margins')};audits=[]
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
    prev=np.load('exotic787/a/private_predictions.npz')
    for k,z in (('initial','cross'),('initial_8','cross_8'),('spaced','spaced')):
        np.testing.assert_equal(pred[k]>p,prev[z]>p)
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



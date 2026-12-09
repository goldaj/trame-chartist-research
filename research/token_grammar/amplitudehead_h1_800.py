"""H1-800: learn direction times amplitude regime, marginalize at inference."""
import json
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.cancelwall_h1 import source
from research.token_grammar.ethteacher_h1_798 import desc,check
from research.token_grammar.extremeshead_d1_708 import soft
from research.token_grammar.wickchoir import read,summary
PROTOCOL="7332cebef384282c4e636992d3d0c5fef6e1822d"
def train(z,xe,target,n):
    k=z.shape[1];b=np.log(.5+np.bincount(target,minlength=n));v=np.zeros((k,n))
    eye=np.eye(n)[target]
    for _ in range(32):
        delta=soft(z@v+b)-eye
        v-=.25*(z.T@delta/len(z)+.1*v)
        b-=.25*delta.mean(0)
    return soft(xe@v+b)[:,n//2:].sum(1)
def run(out):
    check();root=Path(".");folder=root/"input"
    np.testing.assert_equal(soft(np.zeros((1,4)))[:,2:].sum(1),[.5])
    assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.hourly(root,54);t,y,p,q=(dt[k] for k in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);a,ok=source(ht,hx,t-3*tr.H1)
    j=np.minimum(np.searchsorted(ht,t),len(ht)-1);s=np.minimum(np.searchsorted(ht,t-tr.H1),len(ht)-1)
    target=(ht[j]==t)&(ht[s]==t-tr.H1)
    assert np.all(((hx[j,3]>hx[s,3])==y)[target])
    fresh=np.round(np.log(hx[j,1]/hx[j,2]),12)
    med=np.median(np.round(a[:,:,1]-a[:,:,2],12),axis=1)
    amplitude=(fresh>med).astype(int);x=desc(a)
    pred={k:q.copy() for k in ("base","cross","binary","shifted")}
    mo=tr.month(t);adj=np.zeros(len(t),bool)
    for h in np.unique(mo):
        start=int(h.astype("datetime64[s]").astype(int))
        trn=ok&target&(t<start-20*tr.H1);ev=ok&(mo==h)
        if trn.sum()<720 or not ev.any():continue
        assert t[trn].max()<t[ev].min()
        adj|=ev
        xx=x[trn];mu=xx.mean(0);sd=np.maximum(1.,xx.std(0));z=(xx-mu)/sd;xe=(x[ev]-mu)/sd
        yy=y[trn].astype(int);aa=amplitude[trn];prev=yy.mean()
        ts=[("cross",2*yy+aa,4),("binary",yy,2),("shifted",2*yy+np.roll(aa,47),4)]
        for k,r,n in ts:pred[k][ev]=np.clip(q[ev]+.25*(train(z,xe,r,n)-prev),0,1)
    assert adj.any() and all(np.array_equal(w[~adj],q[~adj]) for w in pred.values())
    rec={k:[float(((v>p)==y)[y==b].mean()) for b in (False,True)] for k,v in pred.items()}
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
      auxiliary_count_above=int((target&ok&(amplitude==1)).sum()),auxiliary_total=int((target&ok).sum()),
      recall_nonup_up=rec,
      repairs_harms={k:[int(np.sum(((v>p)==y)&((q>p)!=y))),int(np.sum(((v>p)!=y)&((q>p)==y)))] for k,v in pred.items()},
      changed_vs_cross={k:int(np.sum((v>p)!=(pred["cross"]>p))) for k,v in pred.items()},
      pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))

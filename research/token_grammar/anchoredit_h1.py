"""H1-653: one-edit transfer conditioned on the previous word."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.cancelwall_h1 import source
from research.token_grammar.wickchoir import read,summary
PROTOCOL="38c6dee87bf3c62ab7efd2baf056aa38687ce8d2"
BASE=3**np.arange(7,-1,-1)
N=3**8
ALL=np.arange(N)
DIGITS=(ALL[:,None]//BASE)%3
NEAR=np.stack([ALL+(np.mod(DIGITS[:,j]+k,3)-DIGITS[:,j])*BASE[j]
               for j in range(8) for k in (1,2)],axis=1)
def smooth(v,i,w):
    weights=np.repeat(w,2,axis=1)
    return .5*(v[i]+np.sum(weights*v[NEAR[i]],axis=1)/weights.sum(axis=1))
def word(x):
    return np.sign(np.round(x[:,:,3]-x[:,:,0],12)).astype(int)
def weight(a,b):
    return np.where((a==b)&(a!=0),1.,3.)
def check():
    a=np.array([[1,-1,0,0,0,0,0,0]]);b=np.roll(a,1,axis=1)
    q=np.array([[1,1,0,0,0,0,0,0]])
    assert np.array_equal(np.sort(a),np.sort(b))
    wa,wb=weight(a,q),weight(b,q)
    assert wa[0,0]==1 and wb[0,0]==3 and wa[0,1]==3 and wb[0,1]==1
    i=(q+1)@BASE;z=np.zeros(N);z[NEAR[i[0],0]]=1
    assert smooth(z,i,wa)[0]<smooth(z,i,wb)[0]
    assert len(np.unique(DIGITS@BASE))==N and all(len(set(n))==16 for n in NEAR)
    np.testing.assert_allclose(smooth(np.ones(N),i,wa),1)
    t=np.arange(80)*tr.H1;x=np.tile([10.,14.,8.,12.,1.],(80,1))
    o=t[[55]]-2*tr.H1;f,a=source(t,x,o);g=x.copy();g[54:,:4]*=10;g,b=source(t,g,o)
    assert a.all() and b.all();np.testing.assert_equal(word(f),word(g))
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.hourly(Path("."),54);t,y,p,q=(dt[k] for k in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);x,ok=source(ht,hx,t-2*tr.H1);s=word(x);ix=(s[:,8:]+1)@BASE
    w=weight(s[:,:8],s[:,8:])
    weights=dict(cross=w,rotated=np.roll(w,4,axis=1),uniform=np.ones_like(w))
    pred={k:q.copy() for k in ("base","exact","ridge",*weights)};adj=np.zeros(len(t),bool)
    mo=tr.month(t);unseen=0;unseen_adjusted=0
    for month in np.unique(mo):
        start=int(month.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.H1);ev=ok&(mo==month)
        if train.sum()<720 or not ev.any():continue
        adj|=ev
        count=np.bincount(ix[train],minlength=N)
        totals=np.bincount(ix[train],weights=(y-q)[train],minlength=N)
        i=ix[ev];new=count[i]==0;unseen+=int(new.sum())
        pred["exact"][ev]=np.clip(q[ev]+.5*totals[i]/(1+count[i]),0,1)
        pred["ridge"][ev]=tr.fit(s,q,y,train,ev)
        for k,w in weights.items():
            res=smooth(totals,i,w[ev])/(1+smooth(count,i,w[ev]))
            pred[k][ev]=np.clip(q[ev]+.5*res,0,1)
        unseen_adjusted+=int((new&(pred["cross"][ev]!=q[ev])).sum())
    assert adj.any() and all(np.array_equal(v[~adj],q[~adj]) for v in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
      unseen=unseen,unseen_adjusted=unseen_adjusted,
      changed_vs_rotated=int(((pred["cross"]>p)!=(pred["rotated"]>p)).sum()),
      changed_vs_exact=int(((pred["cross"]>p)!=(pred["exact"]>p)).sum()),
      pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))

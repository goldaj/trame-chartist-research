"""D1-580: directional transfer among time-and-sign inverse words."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.cancelwall_h1 import source
from research.token_grammar.wickchoir import read,summary
PROTOCOL="90f190fdf2771f7e9950c9bc153d24ac385a82b5"
BASE=3**np.arange(3,-1,-1)
N=3**4;ix=np.arange(N)
DIGITS=(ix[:,None]//BASE)%3-1
ANTI=(1-DIGITS[:,::-1])@BASE
def word(x):return np.sign(np.round(x[:,:,3]-x[:,:,0],12).reshape(-1,4,4).sum(2)).astype(int)
def check():
    assert np.array_equal(ANTI[ANTI],ix) and (ANTI==ix).sum()==9
    lo=np.minimum(ANTI,ix);hi=np.maximum(ANTI,ix)
    np.testing.assert_equal(ix,np.where(ix<=ANTI,lo,hi))
    assert len(set(zip(lo,hi)))==45
    z=np.array([[1,1,-1,1],[-1,1,-1,-1]])
    assert (z[0]+1)@BASE==ANTI[(z[1]+1)@BASE]
    t=np.arange(80)*tr.H1;x=np.tile([10.,14.,8.,12.,1.],(80,1))
    o=t[[55]]-2*tr.H1;f,a=source(t,x,o);g=x.copy();g[54:,:4]*=10;g,b=source(t,g,o)
    assert a.all() and b.all();np.testing.assert_equal(word(f),word(g))
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.daily_record(Path("."),38);t,y,p,q=(dt[k] for k in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);x,ok=source(ht,hx,t-tr.DAY-2*tr.H1);s=word(x);ind=(s+1)@BASE
    pred={k:q.copy() for k in ("base","exact","ridge","cross","same")};adj=np.zeros(len(t),bool)
    mo=tr.month(t);unseen=0;transfer=0
    for month in np.unique(mo):
        start=int(month.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.DAY);ev=ok&(mo==month)
        if train.sum()<90 or not ev.any():continue
        adj|=ev
        count=np.bincount(ind[train],minlength=N)
        totals=np.bincount(ind[train],weights=(y-q)[train],minlength=N)
        i=ind[ev];j=ANTI[i];new=count[i]==0;unseen+=int(new.sum())
        transfer+=int((new&(count[j]>0)).sum())
        exact=totals[i]/(1+count[i])
        cross=(totals[i]-totals[j])/(1+count[i]+count[j])
        sym=np.where(i==j,exact,(totals[i]+totals[j])/(1+count[i]+count[j]))
        for k,r in (("exact",exact),("cross",cross),("same",sym)):
            pred[k][ev]=np.clip(q[ev]+.5*r,0,1)
        pred["ridge"][ev]=tr.fit(s,q,y,train,ev)
    assert adj.any() and all(np.array_equal(v[~adj],q[~adj]) for v in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
      unseen=unseen,unseen_with_seen_antipode=transfer,
      auto_antipodal_windows=int((ind[adj]==ANTI[ind[adj]]).sum()),
      changed_vs_symmetric=int(((pred["cross"]>p)!=(pred["same"]>p)).sum()),
      changed_vs_exact=int(((pred["cross"]>p)!=(pred["exact"]>p)).sum()),
      pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))

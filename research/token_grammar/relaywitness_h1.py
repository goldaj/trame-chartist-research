"""Match graph geometry while moving only the interior voice labels."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.cancelwall_h1 import source
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.relaypath_h1 import parse,check as check_source
PROTOCOL="2188842c4eed4e453de08b4f004c831beec212eb"
def shifted(s):
    z=np.c_[s[:,:1],np.roll(s[:,1:-1],5,axis=1),s[:,-1:]]
    np.testing.assert_equal(np.sort(s,axis=1),np.sort(z,axis=1))
    return z
def encode(x):
    op,hi,lo,cl=x.transpose(2,0,1);s=np.sign(np.round(cl-op,12))
    f=parse(lo,hi,s);r=parse(lo,hi,shifted(s))
    np.testing.assert_equal(f[:,:4],r[:,:4])
    m=np.c_[s.mean(1),s[:,-1],f[:,0]]
    return m,f[:,1:],r[:,1:]
def check():
    check_source();lo=np.zeros((1,16));hi=np.ones((1,16));s=np.ones((1,16));s[0,3]=-1
    f=parse(lo,hi,s);r=parse(lo,hi,shifted(s));np.testing.assert_equal(f[:,:4],r[:,:4]);assert f[0,-1]!=r[0,-1]
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.hourly(Path("."),54);t,y,p,q=(dt[k] for k in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);x,ok=source(ht,hx,t-2*tr.H1);m,f,r=encode(x)
    obs=dict(cross=np.c_[m,f],shift=np.c_[m,r],geometry=np.c_[m,f[:,:3]])
    pred={k:q.copy() for k in ("base",*obs)};adj=np.zeros(len(t),bool);mo=tr.month(t)
    for month in np.unique(mo):
        start=int(month.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.H1);te=ok&(mo==month)
        if train.sum()<720 or not te.any(): continue
        adj|=te
        for kn,v in obs.items(): pred[kn][te]=tr.fit(v,q,y,train,te)
    assert adj.any() and all(np.array_equal(v[~adj],q[~adj]) for v in pred.values())
    old=np.load("exotic610/a/private_predictions.npz");np.testing.assert_equal(old["t"],t);np.testing.assert_equal(old["cross"],pred["cross"])
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
      complete_paths=int(f[adj,2].sum()),matched_complete_paths=int(r[adj,2].sum()),
      different_paths=int((f[adj]!=r[adj]).any(1).sum()),
      changed_vs_shift=int(((pred["cross"]>p)!=(pred["shift"]>p)).sum()),
      changed_vs_geometry=int(((pred["cross"]>p)!=(pred["geometry"]>p)).sum()),pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))


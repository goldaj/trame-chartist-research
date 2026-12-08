"""Dyadic bend syntax: compare true parents and across-branch impostors."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
PROTOCOL="56b577de167ca07a1d3a9dec76cffe61d4624713"
def source(t,v,o):
    h=o[:,None]-np.arange(16,-1,-1)*tr.H1
    j=np.minimum(np.searchsorted(t,h),len(t)-1)
    return np.log(v[j]),(t[j]==h).all(1)
def words(x):
    return [np.sign(np.round(x[:,n//2:16:n]-(x[:,:16:n]+x[:,n::n])/2,12)) for n in (8,4,2)]
def pack(a,rotate=False):
    f=[]
    for p,c in zip(a[:-1],a[1:]):
        if rotate:p=np.roll(p,1,axis=1)
        l,r=c[:,::2],c[:,1::2]
        f.extend(((p*(l+r)).mean(1)/2,(p*(l-r)).mean(1)/2))
    return np.column_stack(f)
def check():
    a=[np.array([[1,-1]]),np.array([[1,1,-1,-1]]),np.array([[1,1,1,1,-1,-1,-1,-1]])]
    np.testing.assert_equal(pack(a),[[1,0,1,0]])
    assert not np.array_equal(pack(a),pack(a,True))
    z=np.sin(np.arange(17))[None,:]
    for x,y in zip(words(z),words(z+.02*np.arange(17)+10)):np.testing.assert_equal(x,y)
    t=np.arange(100)*tr.H1;x=np.exp(np.sin(np.arange(100))*.01);o=t[[80]]
    a,ok=source(t,x,o);x[81:]*=60;b,k=source(t,x,o)
    assert ok.all() and k.all();np.testing.assert_equal(a,b)
def run(out):
    check();folder=Path("input")
    assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.hourly(Path("."),54);t,y,p,q=(dt[x] for x in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);a,ok=source(ht,hx[:,3],t-tr.H1);s=words(a)
    x=pack(s);w=pack(s,True)
    m=np.c_[s[0].mean(1),s[1].mean(1),s[2].mean(1),np.sign(a[:,-1]-a[:,-2])]
    obs=dict(cross=np.c_[m,x],rotated=np.c_[m,w],margins=m)
    pred={k:q.copy() for k in ("base",*obs)}
    adj=np.zeros(len(t),bool);mo=tr.month(t)
    for d in np.unique(mo):
        start=int(d.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.H1);ev=ok&(mo==d)
        if train.sum()<720 or not ev.any(): continue
        adj|=ev
        for kn,z in obs.items(): pred[kn][ev]=tr.fit(z,q,y,train,ev)
    assert adj.any() and all(np.array_equal(z[~adj],q[~adj]) for z in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
      window_diff_vs_rotated_pct=float(100*np.any(x[adj]!=w[adj],axis=1).mean()),
      joint_means={k:a[adj].mean(0).tolist() for k,a in (("current",x),("rotated",w))},
      pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))

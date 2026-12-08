"""Four local volume accents and their signed responses before word closure."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.clockrace_d1 import source,check as check_source
PROTOCOL="1b490792db7cb99e5ed102e5869cff5602d7b637"
def pack(r,rank):
    a=np.sign(np.take_along_axis(r,rank[:,:,None],axis=2)[:,:,0])
    b=np.sign(np.where(np.arange(4)[None,None,:]>rank[:,:,None],r,0.).sum(2))
    w=a*b
    return np.c_[a.mean(1),b.mean(1),w.mean(1),(w[:,2:].mean(1)-w[:,:2].mean(1))/2]
def check():
    check_source();r=np.tile([1.,-1.,2.,-3.],(1,4,1))
    v=np.tile([4.,1.,2.,3.],(1,4,1))
    a=pack(r,v.argmax(2));b=pack(r,np.roll(v,1,axis=2).argmax(2))
    np.testing.assert_equal(a,[[1,-1,-1,0]])
    np.testing.assert_equal(b,[[-1,-1,1,0]])
def run(out):
    check();folder=Path("input")
    assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.daily_record(Path("."),38)
    t,y,p,q=(dt[x] for x in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);r,v,ok=source(ht,hx,t-tr.DAY)
    s=np.sign(r);r4=r.reshape(-1,4,4);j=v.reshape(-1,4,4).argmax(2)
    x=pack(r4,j);f=pack(r4,np.ones_like(j));w=pack(r4,np.roll(j,1,axis=1))
    m=np.c_[s.mean(1),s[:,-1],np.clip(abs(r).mean(1),0,4)/4,np.clip(v.mean(1),0,4)/4]
    obs=dict(cross=np.c_[m,x],fixed=np.c_[m,f],rotated=np.c_[m,w],margins=m)
    pred={k:q.copy() for k in ("base",*obs)}
    adj=np.zeros(len(t),bool);mo=tr.month(t)
    for d in np.unique(mo):
        start=int(d.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.DAY);ev=ok&(mo==d)
        if train.sum()<90 or not ev.any(): continue
        adj|=ev
        for kn,z in obs.items(): pred[kn][ev]=tr.fit(z,q,y,train,ev)
    assert adj.any() and all(np.array_equal(z[~adj],q[~adj]) for z in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
      accent_position_pct=(100*np.bincount(j[adj].ravel(),minlength=4)/j[adj].size).tolist(),
      word_diff_vs_rotated_pct=float(100*np.any(x[adj]!=w[adj],axis=1).mean()),
      pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))

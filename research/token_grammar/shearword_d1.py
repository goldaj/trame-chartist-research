"""Compare shear compositions of price and volume in different orders."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.clockrace_d1 import source,check as check_source
PROTOCOL="d09abf3c46345f4b482c8375cf0505bd69e265a6"
SEED=20261208

def mat(r,v,swap=False):
    a=.2*np.tanh(r);b=.2*np.tanh(np.log(np.maximum(v,1e-14)))
    x=np.broadcast_to(np.eye(2),(len(r),2,2)).copy()
    for j in range(r.shape[1]):
        if swap:
            x[:,:,0]+=x[:,:,1]*b[:,j,None]
            x[:,:,1]+=x[:,:,0]*a[:,j,None]
        else:
            x[:,:,1]+=x[:,:,0]*a[:,j,None]
            x[:,:,0]+=x[:,:,1]*b[:,j,None]
    np.testing.assert_allclose(np.linalg.det(x),1.,atol=1e-10)
    return (x-np.eye(2)[None,:,:]).reshape(len(r),4)
def check():
    check_source()
    a=np.array([[1.,-2.]]);b=np.array([[1.,2.]])
    assert not np.allclose(mat(a,b),mat(a,b,True))
    assert not np.allclose(mat(a,b),mat(a[:,::-1],b[:,::-1]))
    np.testing.assert_allclose(mat(a,np.ones_like(b)),mat(a,np.ones_like(b),True))
def run(out):
    check();folder=Path("input")
    assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.daily_record(Path("."),38)
    t,y,p,q=(dt[x] for x in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);r,v,ok=source(ht,hx,t-tr.DAY)
    c=mat(r,v);f=mat(r,v,True);w=mat(r[:,::-1],v[:,::-1])
    m=np.c_[np.sign(r).mean(1),np.sign(r[:,-1]),np.clip(abs(r).mean(1),0,4)/4,
               np.clip(v.mean(1),0,4)/4]
    obs=dict(cross=np.c_[m,c],swapped=np.c_[m,f],reversed=np.c_[m,w],margins=m)
    pred={k:q.copy() for k in ("base",*obs)}
    adj=np.zeros(len(t),bool);mo=tr.month(t)
    for d in np.unique(mo):
        start=int(d.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.DAY);ev=ok&(mo==d)
        if train.sum()<90 or not ev.any(): continue
        adj|=ev
        for kn,v_ in obs.items(): pred[kn][ev]=tr.fit(v_,q,y,train,ev)
    assert adj.any() and all(np.array_equal(v_[~adj],q[~adj]) for v_ in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
      differing_word_pct={k:float(100*(abs(c[adj]-z[adj])>1e-10).any(1).mean())
                          for k,z in (("swapped",f),("reversed",w))},
      mean_frobenius_effect={k:float(np.linalg.norm(c[adj]-z[adj],axis=1).mean())
                            for k,z in (("swapped",f),("reversed",w))},
      pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))

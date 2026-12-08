"""D1-438: signed shear between normalized body and wick channels."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.cancelwall_h1 import source
PROTOCOL="c6c4c23f58642f84c0e6b13b84aa2df99cf094cc"
def pack(a,b,sym=False):
    x=a[:,:-1]*b[:,1:];y=b[:,:-1]*a[:,1:]
    z=x+y if sym else x-y
    return np.c_[z.mean(1),z[:,-7:].mean(1),z[:,-1]]
def fit_token(a):
    op,hi,lo,cl=np.moveaxis(a,-1,0);d=np.maximum(hi-lo,1e-14)
    x=(cl-op)/d;y=(np.minimum(op,cl)-lo-(hi-np.maximum(op,cl)))/d
    m=np.c_[x.mean(1),y.mean(1),x[:,-1],y[:,-1]]
    return m,pack(x,y),pack(x,np.roll(y,3,axis=1)),pack(x,y,True)
def check():
    x=np.array([[1.,0.,-1.,0.,1.]]);y=np.array([[0.,1.,0.,-1.,0.]])
    assert pack(x,y)[0,0]==1 and pack(x[:,::-1],y[:,::-1])[0,0]==-1
    assert y.mean()==np.roll(y,3,axis=1).mean() and np.any(pack(x,y)!=pack(x,np.roll(y,3,axis=1)))
    t=np.arange(80)*tr.H1;x=np.tile([10.,14.,8.,12.,1.],(80,1));o=t[[55]]
    f,a=source(t,x,o-2*tr.H1);x[54,3]=8;y,b=source(t,x,o-2*tr.H1)
    assert a.all() and b.all();np.testing.assert_equal(f,y)
    for v,w in zip(fit_token(f),fit_token(f+11)):np.testing.assert_allclose(v,w,atol=1e-13)
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.daily_record(Path("."),38);t,y,p,q=(dt[x] for x in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);a,ok=source(ht,hx,t-tr.DAY-2*tr.H1);m,z,w,l=fit_token(a)
    obs=dict(cross=np.c_[m,z],rotate=np.c_[m,w],symmetric=np.c_[m,l],margins=m)
    pred={k:q.copy() for k in ("base",*obs)};adj=np.zeros(len(t),bool);mo=tr.month(t)
    for d in np.unique(mo):
        start=int(d.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.DAY);ev=ok&(mo==d)
        if train.sum()<90 or not ev.any():continue
        adj|=ev
        for kn,x in obs.items():pred[kn][ev]=tr.fit(x,q,y,train,ev)
    assert adj.any() and all(np.array_equal(v[~adj],q[~adj]) for v in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
      absolute_mean_shear={k:float(abs(v[adj,0]).mean()) for k,v in (("current",z),("rotate",w))},
      sign_difference_vs_rotation=int((np.sign(z[adj,0])!=np.sign(w[adj,0])).sum()),
      pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))

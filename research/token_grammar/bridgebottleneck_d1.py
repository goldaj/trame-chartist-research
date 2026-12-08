"""D1-557: train-only cross-view bottleneck."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.cancelwall_h1 import source
from research.token_grammar.wickchoir import read,summary
PROTOCOL="aec1e63928753a9e7736e0ad0156c1f03325add3"
def data(x):
    op,hi,lo,cl=x.transpose(2,0,1)
    b=np.sign(np.round(cl-op,12));w=np.sign(np.round(np.minimum(op,cl)-lo-(hi-np.maximum(op,cl)),12))
    return b[:,:8],w[:,8:],np.c_[b[:,:8].mean(1),b[:,8:].mean(1)]
def fit_basis(x,z):
    x=x-x.mean(0);z=z-z.mean(0)
    return np.linalg.svd(x.T@z,full_matrices=False)[0][:,:2]
def check():
    x=np.array([[-1.,0.],[1,0],[0,0],[0,0]])
    assert abs((x.T@x)[0,0])>abs((x.T@np.roll(x,1,axis=0))[0,0])
    t=np.arange(80)*tr.H1;x=np.tile([10.,14.,8.,12.,1.],(80,1))
    o=t[[55]];f,a=source(t,x,o-2*tr.H1);x[54:,:4]*=10;g,b=source(t,x,o-2*tr.H1)
    assert a.all() and b.all()
    for i,j in zip(data(f),data(g)):np.testing.assert_equal(i,j)
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.daily_record(Path("."),38);t,y,p,q=(dt[k] for k in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);x,ok=source(ht,hx,t-tr.DAY-2*tr.H1)
    b,w,m=data(x)
    keys=("cross","rotation","pca","fixed","margins")
    pred={k:q.copy() for k in ("base",*keys)}
    sq={k:0. for k in ("base",*keys)}
    adj=np.zeros(len(t),bool);mo=tr.month(t)
    for month in np.unique(mo):
        start=int(month.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.DAY);ev=ok&(mo==month)
        if train.sum()<90 or not ev.any():continue
        adj|=ev
        center=b-b[train].mean(0); wx=w[train]; mu=wx.mean(0)
        obs=dict(cross=center@fit_basis(b[train],wx),
            rotation=center@fit_basis(b[train],np.roll(wx,1,axis=0)),
            pca=center@fit_basis(b[train],b[train]),fixed=b[:,[3,7]],margins=np.empty((len(t),0)))
        sq["base"]+=float(np.square(w[ev]-mu).sum())
        for kn,v in obs.items():
            f=np.c_[m,v]
            pred[kn][ev]=tr.fit(f,q,y,train,ev)
            e=f-f[train].mean(0);a=e[train]
            beta=np.linalg.solve((a.T@a)/len(a)+.1*np.eye(a.shape[1]),a.T@(wx-mu)/len(a))
            sq[kn]+=float(np.square(w[ev]-(mu+e[ev]@beta)).sum())
    assert adj.any() and all(np.array_equal(v[~adj],q[~adj]) for v in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
      auxiliary_mse={k:v/(8*adj.sum()) for k,v in sq.items()},
      changed_vs_rotation=int(((pred["cross"]>p)!=(pred["rotation"]>p)).sum()),
      changed_vs_pca=int(((pred["cross"]>p)!=(pred["pca"]>p)).sum()),pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))

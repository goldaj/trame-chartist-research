"""H1-660: quantization preserving separate positive and negative remainders."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.cancelwall_h1 import source
from research.token_grammar.wickchoir import read,summary
PROTOCOL="3e2aed841efef784ac5d1556ec796086481843a3"
def pulses(x,mode):
    n,k=x.shape;u=np.zeros((n,k));left=np.zeros(n);right=left.copy()
    state=np.zeros((n,k))
    for j,z in enumerate(x.T):
        if mode=="dual":
            left+=np.maximum(z,0);right+=np.maximum(-z,0)
            p=np.floor(left);m=np.floor(right)
            u[:,j]=p-m;left-=p;right-=m
        elif mode=="single":
            left+=z;u[:,j]=np.trunc(left);left-=u[:,j]
        else:
            u[:,j]=np.trunc(z);left+=z-u[:,j]
        state[:,j]=left-right
        np.testing.assert_allclose(u[:,:j+1].sum(1)+state[:,j],x[:,:j+1].sum(1),rtol=1e-12,atol=1e-9)
        if mode!="flat":assert (abs(left)<1).all() and (abs(right)<1).all()
    return u,state
def pack(u,s):
    return np.c_[u.mean(1),(u!=0).mean(1),u[:,-4:].mean(1),s[:,-1]]
def encode(x):
    op,hi,lo,cl=x.transpose(2,0,1)
    span=np.round(hi-lo,12)
    den=np.maximum(np.median(span[:,:4],axis=1),1e-12)
    z=np.round(cl[:,4:]-op[:,4:],12)/den[:,None]
    p=np.maximum(z,0).sum(1);m=np.maximum(-z,0).sum(1)
    common=np.c_[z.sum(1)/np.maximum(p+m,1e-14),np.sign(z[:,-1]),np.log1p(p),np.log1p(m)]
    return common,*(pack(*pulses(z,k)) for k in ("dual","single","flat"))
def check():
    x=np.array([[.6,-.6,.6,-.6]])
    a,b,c=(pulses(x,k)[0] for k in ("dual","single","flat"))
    assert a.tolist()==[[0,0,1,-1]] and not b.any() and not c.any()
    np.testing.assert_equal(pulses(x,"dual")[0],pulses(np.c_[x,1.2],"dual")[0][:,:4])
    t=np.arange(80)*tr.H1;x=np.tile([10.,14.,8.,12.,1.],(80,1))
    o=t[[55]]-2*tr.H1;f,a=source(t,x,o);g=x.copy();g[54:,:4]*=10;h,b=source(t,g,o);j,c=source(t,x*7,o)
    assert a.all() and b.all() and c.all()
    for i,k,l in zip(encode(f),encode(h),encode(j)):np.testing.assert_equal(i,k);np.testing.assert_equal(i,l)
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.hourly(Path("."),54);t,y,p,q=(dt[k] for k in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);x,ok=source(ht,hx,t-2*tr.H1);m,f,r,u=encode(x)
    obs=dict(cross=np.c_[m,f],single=np.c_[m,r],margins=m,flat=np.c_[m,u])
    pred={k:q.copy() for k in ("base",*obs)};adj=np.zeros(len(t),bool);mo=tr.month(t)
    for month in np.unique(mo):
        start=int(month.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.H1);te=ok&(mo==month)
        if train.sum()<720 or not te.any(): continue
        adj|=te
        for kn,v in obs.items():pred[kn][te]=tr.fit(v,q,y,train,te)
    assert adj.any() and all(np.array_equal(v[~adj],q[~adj]) for v in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
      active_density={k:float(v[adj,1].mean()) for k,v in zip(('dual','single','flat'),(f,r,u))},
      different_words=int((f[adj]!=r[adj]).any(1).sum()),
      changed_vs_single=int(((pred["cross"]>p)!=(pred["single"]>p)).sum()),pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))

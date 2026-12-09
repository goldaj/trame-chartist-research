"""D1-777: convex fusion of four chronological out-of-fold grammar heads."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr, returnload_d1_767 as r, oddletter_d1_776 as o
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit
PROTOCOL="18eda426c3226c20d93ca67122de0f9737e30cc3"
KEYS=("return_m1","return_m5","odd_m1","odd_m5")

def simplex(x):
    z=np.sort(x)[::-1]
    k=np.arange(1,len(x)+1)
    v=(np.cumsum(z)-1)/k
    j=np.flatnonzero(z>v)[-1]
    return np.maximum(x-v[j],0)

def optimize(x,y):
    # Models predict as p + X @ w; y already centered around p.
    a=x.T@x/len(x)+.0001*np.eye(x.shape[1])
    u=np.ones(x.shape[1])/x.shape[1]
    b=x.T@y/len(y)+.0001*u
    step=1/np.linalg.eigvalsh(a)[-1]
    w=u.copy()
    for _ in range(1000):w=simplex(w-step*(a@w-b))
    assert abs(w.sum()-1)<1e-12 and w.min()>=0
    return w

def check():
    np.testing.assert_array_equal(simplex(np.array([2.,-3.])),[1,0])
    x=np.array([[.4,-.4],[-.4,.4]]*4)
    w=optimize(x,x[:,0])
    assert w[0]>.99 and w[1]<.01
    r.check();o.check()

def correction(x,y,train,sel):
    hit=x[:,0]>0
    run=hit[sel]
    z=np.zeros(len(sel))
    if (train&hit).any() and run.any():z[run]=fit(x,y,train&hit,sel[run])
    return z

def run(out):
    check();root=Path(".");f=root/"input"
    pins=tr.validate_minute_sources(f,root/"input-manifest.json")
    assert sha256(tr.files(f,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,base=tr.daily_record(root,38);t,y,p,q=(dt[n] for n in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    ht,hx=read("H1",f,tr.H1);mt,mx=read("M1",f,60)
    stamp=lambda x:int(np.datetime64(x,"s").astype(int))
    ts=ht[(ht>=stamp("2013-01-01"))&(ht%tr.DAY==0)]
    old,oo=gather(ht,np.log(hx[:,3]),ts,tr.DAY,1);yy=old[:,-1]>old[:,0]
    ii=np.searchsorted(ts,t)
    assert np.array_equal(ts[ii],t) and np.array_equal(yy[ii],y)
    end=ts-2*tr.DAY
    r1,g1=r.forms(mt,mx,end,1);r5,g5=r.forms(mt,mx,end,5);ox,og=o.forms(mt,mx,end)
    sx=[r1["full"],r5["full"],ox["full"],ox["coarse"]]
    eligible=oo&g1&g5&og
    lo=[];target=[];vol={}
    for year in range(2014,2017):
        a,b=stamp(f"{year}-01-01"),stamp(f"{year+1}-01-01")
        train=eligible&(ts<a-20*tr.DAY)
        ev=eligible&(ts>=a)&(ts<b)
        assert not (train&ev).any() and ts[train].max()<ts[ev].min()
        j=np.flatnonzero(ev)
        lo.append(.5*np.stack([correction(z,yy,train,j) for z in sx],axis=1))
        target.append(yy[ev]-yy[train].mean())
        vol[str(year)]=[int(train.sum()),int(ev.sum())]
    X=np.concatenate(lo);Y=np.concatenate(target)
    w=optimize(X,Y)
    mse=((X-Y[:,None])**2).mean(0)
    best=int(np.argmin(mse))
    adj=eligible[ii];sel=ii[adj]
    train=eligible&(ts<stamp("2017-01-01")-20*tr.DAY)
    z=np.stack([correction(v,yy,train,sel) for v in sx],axis=1)
    arms=dict(zip(KEYS,z.T))|{"static_best":z[:,best],"uniform":z.mean(1),"cross":z@w}
    pp={"base":q.copy()}
    for k,v in arms.items():
        pp[k]=q.copy();pp[k][adj]=np.clip(q[adj]+.5*v,0,1)
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      minute_pins=pins,grammar_sha256={v.__name__:sha256(Path(v.__file__).read_bytes()).hexdigest() for v in (r,o)},
      h1_sha256=tr.SOURCE,reference_sha256=base,keys=KEYS,
      validation_mse=mse.tolist(),weight=w.tolist(),selected_static=KEYS[best],
      validation_mse_weighted=float(((Y-X@w)**2).mean()),validation_mse_uniform=float(((Y-X.mean(1))**2).mean()),
      folds=vol,n_final_train=int(train.sum()),coverage=int(adj.sum()),
      matched=summary(t[adj],y[adj],p[adj],{k:v[adj] for k,v in pp.items()}),pooled=summary(t,y,p,pp))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pp)
if __name__=="__main__":
    run(Path(sys.argv[1]))

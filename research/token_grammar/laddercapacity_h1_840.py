"""H1-840: fixed causal ALTLADDER representation with capacity controls."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit
from research.token_grammar.altladder_h1_838 import make,check
PROTOCOL="1a09a62718ecaa4293f4c2c9ba1e3886057d8c35"
PARENT="70a12246a6da53fb2304b9c2f0eb7d4dbfabdb20"
def net(A,Y,B,width,seed):
    rng=np.random.default_rng(seed)
    mean=A.mean(0);sd=np.maximum(A.std(0),.05)
    a=(A-mean)/sd;b=(B-mean)/sd;y=Y-Y.mean()
    w=rng.normal(size=(a.shape[1],width))*np.sqrt(2/(a.shape[1]+width))
    h0=np.zeros(width);v=np.zeros(width);p={}
    for epoch in range(1,81):
        h=np.tanh(a@w+h0);hc=h-h.mean(0)
        e=hc@v-y
        g=(e[:,None]*v[None,:])*(1-h*h)/len(a)
        v-=.1*((hc.T@e)/len(a)+.02*v)
        w-=.1*(a.T@g+.02*w)
        h0-=.1*g.sum(0)
        if epoch in (12,80):
            z=np.tanh(a@w+h0)
            p[epoch]=(np.tanh(b@w+h0)-z.mean(0))@v
    return p


def check_net():
    a=np.linspace(-2,2,64)
    x=np.c_[a,a%1,np.sign(a)]
    y=(a>0).astype(float)
    z=net(x,y,x,8,41)
    assert np.isfinite(z[80]).all()
    assert abs(z[80].mean())<1e-14
    assert np.linalg.norm(z[80]-y+.5)<np.linalg.norm(z[12]-y+.5)


def run(out):
    check_net();check();root=Path(".");f=root/"input"
    pins=tr.validate_minute_sources(f,root/"input-manifest.json")
    assert sha256(tr.files(f,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,base=tr.hourly(root,54);t,y,p,q=(dt[n] for n in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    ht,hx=read("H1",f,tr.H1);mt,mx=read("M1",f,60)
    stamp=lambda x:int(np.datetime64(x,"s").astype(int))
    ts=ht[(ht>=stamp("2013-01-01"))]
    old,oo=gather(ht,np.log(hx[:,3]),ts,tr.H1,1);yy=old[:,-1]>old[:,0]
    ii=np.searchsorted(ts,t)
    assert np.array_equal(ts[ii],t) and np.array_equal(yy[ii],y)
    end=ts-3*tr.H1
    mat,complete=make(mt,mx,end)
    ok=oo&complete
    embargo=stamp("2017-01-01")-20*tr.H1
    short=(ts>=stamp("2015-01-01"))&(ts<embargo)&ok
    rich=(ts<embargo)&ok
    adj=ok[ii];pp={"base":q.copy()}
    assert rich.sum()>short.sum()>15000 and adj.any()
    full=mat["full"]
    closed=ok&(full[:,0]>0); selected=closed[ii]
    A=full[:,1:4]
    np.testing.assert_allclose((full[closed,3]-full[closed,4])*30,full[closed,2],atol=1e-12,rtol=0)
    trainloss={}
    for label,train in (("short",short),("long",rich)):
        eligible=train&closed
        ca=ii[selected]
        for j,z in (("ridge_full",full),("ridge_clean",A)):
            k=j+"_"+label
            pp[k]=q.copy()
            pp[k][selected]=np.clip(q[selected]+.5*fit(z,yy,eligible,ca),0,1)
        for width in (8,48):
            both=[net(A[eligible],yy[eligible],np.vstack([A[eligible],A[ca]]),width,seed) for seed in (41,73)]
            for epoch in (12,80):
                k=f"net_{width}_{epoch}_{label}"
                delta=(both[0][epoch]+both[1][epoch])*.5
                cut=int(eligible.sum())
                trainloss[k]=float(np.mean((delta[:cut]-yy[eligible]+yy[eligible].mean())**2))
                pp[k]=q.copy()
                pp[k][selected]=np.clip(q[selected]+.5*delta[cut:],0,1)
    pp["cross"]=pp.pop("net_48_80_long")
    result=dict(protocol=PROTOCOL,parent= PARENT,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      minute_pins=pins,h1_sha256=tr.SOURCE,reference_sha256=base,n_short=int(short.sum()),n_long=int(rich.sum()),
      coverage=int(adj.sum()),closed_origins=int(selected.sum()),train_mse=trainloss,
      matched=summary(t[adj],y[adj],p[adj],{k:v[adj] for k,v in pp.items()}),pooled=summary(t,y,p,pp))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pp)
if __name__=="__main__":
    run(Path(sys.argv[1]))

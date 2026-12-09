"""H1-743: monotone calibration of one ordinal grammar field."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.cancelwall_h1 import source
from research.token_grammar.wickchoir import read,summary
PROTOCOL="55e5b2b370bfd6585716eb58ad1028567b4a80de"
def feature(x):
    c=x[:,:,3]
    s=np.sign(np.round(c[:,-1:]-c[:,:-1],12))
    return np.round(s[:,-4:].mean(1)-s.mean(1),12)
def pava(v,n):
    blocks=[]
    for i,(a,b) in enumerate(zip(v,n)):
        blocks.append([i,i+1,a*b,int(b)])
        while len(blocks)>1 and blocks[-2][2]*blocks[-1][3]>blocks[-1][2]*blocks[-2][3]:
            j,k,p,q=blocks.pop();i,j0,u,w=blocks.pop()
            blocks.append([i,k,u+p,w+q])
    out=np.zeros_like(v)
    for i,j,z,w in blocks:out[i:j]=z/w
    return out,len(blocks)
def fit(x,y,ev):
    cuts=np.unique(np.quantile(x,np.arange(1,8)/8))
    i=np.searchsorted(cuts,x,"right");j=np.searchsorted(cuts,ev,"right")
    n=np.bincount(i,minlength=len(cuts)+1);m=np.bincount(i,weights=y,minlength=len(cuts)+1)
    valid=np.flatnonzero(n);w=n[valid];z=m[valid]/w
    u,nu=pava(z,w);d,nd=pava(-z,w);d=-d
    ahead=np.sum(w*(u-z)**2)<=np.sum(w*(d-z)**2)
    a,groups=(u,nu) if ahead else (d,nd)
    return np.interp(j,valid,a),np.interp(j,valid,z),ahead,len(valid),groups
def check():
    z,k=pava(np.array([1.,0.,3.]),np.array([1,3,2]))
    np.testing.assert_equal(z,[.25,.25,3.]);assert k==2
    x=np.arange(100);a,b,c,n,k=fit(x,x,x)
    assert c and k==n and np.all(np.diff(a)>=0);np.testing.assert_equal(a,b)
    t=np.arange(80)*tr.H1;x=np.tile([10.,14.,8.,12.,1.],(80,1))
    o=t[[55]]-2*tr.H1;f,a=source(t,x,o);g=x.copy();g[54:,:4]*=10;g,b=source(t,g,o)
    assert a.all() and b.all();np.testing.assert_equal(feature(f),feature(g))
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.hourly(Path("."),54);t,y,p,q=(dt[k] for k in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);end=t-2*tr.H1
    x,ok=source(ht,hx,end);f=feature(x)
    keys=("cross","bins","linear")
    pred={k:q.copy() for k in ("base",*keys)}
    adj=np.zeros(len(t),bool);mo=tr.month(t);inc=0;cells=[];groups=[]
    for m in np.unique(mo):
        start=int(m.astype("datetime64[s]").astype(int))
        use=np.flatnonzero(ok&(t<start-20*tr.H1))[-1440:];ev=ok&(mo==m)
        if len(use)<720 or not ev.any():continue
        train=np.zeros(len(t),bool);train[use]=True
        a,b,d,c,g=fit(f[train],y[train]-q[train],f[ev])
        inc+=int(d);cells.append(c);groups.append(g);adj|=ev
        pred["cross"][ev]=np.clip(q[ev]+.5*a,0,1)
        pred["bins"][ev]=np.clip(q[ev]+.5*b,0,1)
        pred["linear"][ev]=tr.fit(f[:,None],q,y,train,ev)
    assert adj.any() and all(np.array_equal(w[~adj],q[~adj]) for w in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
            increasing_months=inc,months=len(cells),median_bins=float(np.median(cells)),median_groups=float(np.median(groups)),
      repairs_harms={k:[int(np.sum(((w>p)==y)&((q>p)!=y))),int(np.sum(((w>p)!=y)&((q>p)==y)))] for k,w in pred.items()},pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))


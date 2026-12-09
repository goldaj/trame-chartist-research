"""H1-823: no new grammar; test closed-only application and fitting."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit
from research.token_grammar import medianbraid_h1_822 as median
from research.token_grammar import uniquerepair_h1_820 as repair
PROTOCOL="7488880991f29feab48fb0c57834599c4241e698"


def run(out):
    root=Path(".");f=root/"input"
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
    end=ts-3*tr.H1; embargo=stamp("2017-01-01")-20*tr.H1
    experiments={}; private={}
    for name,obj in (("median",median),("repair",repair)):
        obj.check(); mat,complete=obj.make(mt,mx,end);ok=oo&complete
        x=mat["full"];closed=x[:,0]>0
        adj=ok[ii];c=closed[ii]&adj;opened=adj&~c
        short=(ts>=stamp("2015-01-01"))&(ts<embargo)&ok
        rich=(ts<embargo)&ok
        assert np.all(x[~closed]==0) and adj.any() and c.any() and opened.any()
        for label,train in (("short",short),("long",rich)):
            a=q.copy();b=q.copy(); z=q.copy()
            a[adj]=np.clip(q[adj]+.5*fit(x,yy,train,ii[adj]),0,1)
            b[c]=a[c]
            z[c]=np.clip(q[c]+.5*fit(x,yy,train&closed,ii[c]),0,1)
            assert np.array_equal(a[c],b[c]) and np.array_equal(b[~c],q[~c]) and np.array_equal(z[~c],q[~c])
            pp=dict(base=q,global_fit=a,application_only=b,cross=z)
            stats={}
            for kn,k in [("pooled",np.ones(len(t),bool)),("matched",adj),("closed",c),("open",opened)]:
                stats[kn]=summary(t[k],y[k],p[k],{j:v[k] for j,v in pp.items()})
            experiments[name+"_"+label]=dict(n_train=int(train.sum()),n_closed_train=int((train&closed).sum()),**stats)
            private.update({f"{name}_{label}_{j}":v for j,v in pp.items()})
        private[f"{name}_closed"]=c
    out.mkdir(parents=True,exist_ok=True)
    results=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
                 source_h1=tr.SOURCE,source_m1=pins,source_cut=base,experiments=experiments)
    (out/"metrics.json").write_text(json.dumps(results,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,**private)
if __name__=="__main__":
    run(Path(sys.argv[1]))

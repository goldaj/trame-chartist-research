"""D1-810: capacity-by-iterations on two frozen minute grammar representations."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
import sklearn
from sklearn.ensemble import HistGradientBoostingClassifier as Tree
from research.token_grammar import triscope as tr, brackettruce_d1_807 as af, jointtighten_d1_808 as bh
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit
PROTOCOL="570f5d3ba457812b6842d2b139af494c3ea10811"
SEED=20261209

def tree(x,y,ev,leaves,steps):
    m=Tree(max_leaf_nodes=leaves,max_iter=steps,learning_rate=.05,l2_regularization=1,
           min_samples_leaf=20,max_bins=16,early_stopping=False,random_state=SEED)
    m.fit(x,y)
    assert m.n_iter_==steps
    return m.predict_proba(ev)[:,1]

def run(out):
    af.check();bh.check()
    root=Path(".");f=root/"input"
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
    a,u=af.forms(mt,mx,end);b,v=bh.forms(mt,mx,end)
    x=np.c_[a["full"],b["full"]]
    assert x.shape[1]==13
    good=oo&u&v
    embargo=stamp("2017-01-01")-20*tr.DAY
    long=(ts<embargo)&good
    short=(ts>=stamp("2015-01-01"))&long
    test=ii[good[ii]];adj=good[ii]
    assert ts[long].max()<end[test].min() and len(test)>1500
    z={"base":q.copy(),"ridge":q.copy()}
    z["ridge"][adj]=np.clip(q[adj]+.5*fit(x,yy,long,test),0,1)
    for leaves in (3,15):
        for steps in (1,20,80):
            name="cross" if (leaves,steps)==(15,80) else f"tree{leaves}_{steps}"
            p2=tree(x[long],yy[long],x[test],leaves,steps)
            z[name]=q.copy(); z[name][adj]=np.clip(q[adj]+.5*(p2-yy[long].mean()),0,1)
    p2=tree(x[short],yy[short],x[test],15,80)
    z["short15_80"]=q.copy();z["short15_80"][adj]=np.clip(q[adj]+.5*(p2-yy[short].mean()),0,1)
    obj=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      minute_pins=pins,h1_sha256=tr.SOURCE,reference_sha256=base,n_train=int(long.sum()),train_short=int(short.sum()),
      sklearn_version=sklearn.__version__,
      coverage=int(adj.sum()),pooled=summary(t,y,p,z),matched=summary(t[adj],y[adj],p[adj],{k:v[adj] for k,v in z.items()}))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(obj,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,support=adj,**z)
if __name__=="__main__":
    run(Path(sys.argv[1]))

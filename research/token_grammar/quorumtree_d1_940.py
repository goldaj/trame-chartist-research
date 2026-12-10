"""D1-940: contrast a deterministic tree with Ridge on frozen quorum features."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
import sklearn
from sklearn.tree import DecisionTreeRegressor
from research.token_grammar import triscope as tr
from research.token_grammar import borrowed_d1_938 as boq
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit

def run(out):
    boq.check()
    root=Path(".");f=root/"input"
    assert sha256(tr.files(f,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,base=tr.daily_record(root,38);t,y,p,q=(dt[n] for n in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    ht,hx=read("H1",f,tr.H1)
    stamp=lambda x:int(np.datetime64(x,"s").astype(int))
    ts=ht[(ht>=stamp("2012-01-01"))&(ht%tr.DAY==0)]
    old,oo=gather(ht,np.log(hx[:,3]),ts,tr.DAY,1); yy=old[:,-1]>old[:,0]
    ii=np.searchsorted(ts,t)
    assert np.array_equal(ts[ii],t) and np.array_equal(yy[ii],y)
    mat,complete,active=boq.make(ht,hx,ts-2*tr.DAY);ok=oo&complete
    emb=stamp("2017-01-01")-20*tr.DAY
    early=(ts<emb)&ok
    cohorts={"long":early&(ts>=stamp("2013-01-01")),"early":early}
    pp={"base":q.copy()};leaves={}
    for tag in ("front","fixed_a","fixed_b","soft","matched","duration","simple"):
        x=mat[tag];has=ok&(x[:,0]>0);mon=has[ii];judge=ii[mon]
        for cn,trn in cohorts.items():
            a=trn&has
            assert np.sum(a)>256
            feature=x[a]; target=yy[a].astype(float);mu=target.mean()
            for model in ("ridge","tree2","tree4"):
                key=tag+"_"+model+"_"+cn
                pp[key]=q.copy()
                if model=="ridge":diff=fit(x,yy,a,judge)
                else:
                    tree=DecisionTreeRegressor(max_depth=int(model[-1]),min_samples_leaf=32,random_state=20261210)
                    tree.fit(feature,target)
                    diff=tree.predict(x[judge])-mu
                    leaves[key]=int(tree.get_n_leaves())
                pp[key][mon]=np.clip(q[mon]+.5*diff,0,1)
    pp["cross"]=pp.pop("front_tree2_long")
    out.mkdir(parents=True,exist_ok=True)
    pack=dict(protocol="D1-940-pre",sklearn=sklearn.__version__,
              source=tr.SOURCE,reference=base,feature_sha256=sha256(Path(boq.__file__).read_bytes()).hexdigest(),
              implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
              coverage=int(ok[ii].sum()),train={k:int(v.sum()) for k,v in cohorts.items()},leaves=leaves,
              closures_by_arm=dict(front=int((ok&active)[ii].sum())),pooled=summary(t,y,p,pp))
    (out/"metrics.json").write_text(json.dumps(pack,indent=2,sort_keys=True)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,**pp)
if __name__=="__main__":run(Path(sys.argv[1]))

"""D1-736: a fixed segmentation, a bounded capacity/time comparison."""
import json,sys,time
from hashlib import sha256
from pathlib import Path
import numpy as np
from sklearn import __version__ as sklearn_version
from sklearn.ensemble import ExtraTreesRegressor
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit
from research.token_grammar.inversionchain_d1_735 import pack,check,daily_fields

PROTOCOL="ba6c3ccbaa1c105de72b2b31c975b91448e6bfcc"


def forest(x,y,z,depth,seed):
    m=ExtraTreesRegressor(n_estimators=64,max_depth=depth,min_samples_leaf=25,max_features=1.0,
                          bootstrap=False,n_jobs=1,random_state=seed,warm_start=True)
    label=y.astype(float)-y.mean()
    then=time.process_time();m.fit(x,label); cpu=[time.process_time()-then]
    pred=lambda: m.predict(z)-m.predict(x).mean()
    a=pred(); first=list(m.estimators_)
    m.set_params(n_estimators=256)
    then=time.process_time();m.fit(x,label); cpu.append(time.process_time()-then)
    assert all(t is m.estimators_[i] for i,t in enumerate(first))
    return np.array([a,pred()]),cpu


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
    s,a,b,proxy,ok=daily_fields(ht,hx,mt,mx,end)
    _s,_a,prev,_proxy,op=daily_fields(ht,hx,mt,mx,end-tr.DAY)
    good=oo&ok&op
    embargo=stamp("2017-01-01")-20*tr.DAY
    short=(ts>=stamp("2015-01-01"))&(ts<embargo)&good
    rich=(ts<embargo)&good
    adj=good[ii];sel=ii[adj];pp={"base":q.copy()};cpu={}
    x=pack(s,b,a)
    assert (short.sum(),rich.sum(),adj.sum())==(705,1433,1826)
    def add(k,v):
        pp[k]=q.copy();pp[k][adj]=np.clip(q[adj]+.5*v,0,1)
    for label,train in (("short",short),("long",rich)):
        add("ridge_"+label,fit(x,yy,train,sel))
        for depth in (2,6):
            arr=[];runs=[]
            for seed in (11,23):
                preds,cost=forest(x[train],yy[train],x[sel],depth,seed)
                arr.append(preds);runs.append(cost)
            cpu[f"{label}_depth{depth}"]=np.mean(runs,axis=0).tolist()
            for trees,v in zip((64,256),np.mean(arr,axis=0)):
                add(f"depth{depth}_tree{trees}_{label}",v)
    pp["cross"]=pp.pop("depth6_tree256_long")
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      minute_pins=pins,h1_sha256=tr.SOURCE,reference_sha256=base,n_short=int(short.sum()),n_long=int(rich.sum()),
      sklearn=sklearn_version,coverage=int(adj.sum()),pooled=summary(t,y,p,pp))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    (out/"timing_cpu_seconds.json").write_text(json.dumps(cpu,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pp)
if __name__=="__main__":
    run(Path(sys.argv[1]))

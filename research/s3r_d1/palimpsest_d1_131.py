"""PALIMPSEST: class-preserving weighting by size of observed target."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.s3r_exotic.dr8 import H1,SOURCE,read,files,month,confusion,ba
from research.s3r_exotic.orbit import ridge
from research.s3r_d1.compass_d1 import daily,cohort,encode as original,DAY,END
from research.s3r_d1.quarter import check as check_base

from research.s3r_d1 import twin as base_twin

PROTOCOL="de18a386ff14be33b9848d9c4999d3df3cde3ccc"
CONTROLS=("additive","quiet","shuffled")


def w_ridge(a,b,y,w):
    total=w.sum()
    mean=np.average(a,weights=w,axis=0)
    normal=np.maximum(1.,np.sqrt(np.average((a-mean)**2,weights=w,axis=0)))
    x=np.c_[np.ones(len(a)),(a-mean)/normal]
    z=np.c_[np.ones(len(b)),(b-mean)/normal]
    fit=np.linalg.solve(x.T@(x*w[:,None])/total+np.diag([0]+[.1]*a.shape[1]),x.T@(w*y)/total)
    return np.clip(z@fit,0,1)


def effective(w):
    return float(w.sum()**2/np.sum(w*w))


def strength(path,ix):
    q=np.log(path[:,-1])
    hist=q[ix[:,None]+np.arange(-20,1)]
    vol=np.maximum(1e-8,np.median(np.abs(np.diff(hist,axis=1)),axis=1))
    return np.round(np.abs(q[ix+1]-q[ix])/vol,10)


def plans(z,label):
    weights={k:np.ones(len(z)) for k in ("palimpsest","quiet","shuffled")}
    rng=np.random.default_rng(20261206)
    for cls in (True,False):
        ix=np.flatnonzero(label==cls)
        j=ix[np.argsort(z[ix],kind="stable")]
        cut=len(j)//2
        for k,pos in (("palimpsest",j[cut:]),("quiet",j[:len(j)-cut]),
                      ("shuffled",rng.permutation(j)[cut:])):
            arr=weights[k]
            arr[pos]=3.
            arr[ix]*=len(j)/arr[ix].sum()
            assert np.isclose(arr[ix].sum(),len(j))
    return weights


def weighted(x,y,t,z,train,score):
    a=x[train]; b=x[score]; lab=y[train]
    weights=plans(z[train],lab)
    result={k:w_ridge(a,b,lab,ww) for k,ww in weights.items()}
    return result,{k:effective(ww) for k,ww in weights.items()}


def check():
    base_twin.check()
    rng=np.random.default_rng(99)
    x=rng.normal(size=(30,7))
    y=np.arange(30)%3==0
    z=rng.random(30)
    w=rng.random(20)+.1
    np.testing.assert_allclose(w_ridge(x[:20],x[20:],y[:20],np.ones(20)),ridge(x[:20],x[20:],y[:20]),atol=1e-14)
    tr=np.arange(30)<20
    a,_=weighted(x,y,np.arange(30),z,tr,~tr)
    y[~tr]=~y[~tr]
    z[~tr]+=5000
    b,_=weighted(x,y,np.arange(30),z,tr,~tr)
    for k in a:
        np.testing.assert_array_equal(a[k],b[k])
    p=np.exp(.1*np.arange(23))[:,None]
    before=strength(p,np.array([20,21]))
    np.testing.assert_array_equal(before,strength(p*37,np.array([20,21])))
    np.testing.assert_array_equal(before,[1.,1.])


def report(t,y,prior,pred):
    months,inv=np.unique(month(t),return_inverse=True)
    draws=np.random.default_rng(20261206).integers(len(months),size=(2000,len(months)))
    score={}; boot={}
    for name,p in pred.items():
        cm=confusion(y,p,prior)
        blocks=np.array([cm[inv==i].sum(0) for i in range(len(months))])
        boot[name]=ba(blocks[draws].sum(1))
        score[name]=dict(ba=float(ba(cm.sum(0))),brier=float(np.mean((p-y)**2)),
                         ci95=np.quantile(boot[name],[.025,.975]).tolist())
    out=dict(n=len(y),scores=score)
    if len(months)==60:
        out["paired_month"]={k:dict(ci95=np.quantile(boot["palimpsest"]-boot[k],[.025,.975]).tolist(),
                                    lower_corrected=float(np.quantile(boot["palimpsest"]-boot[k],.05/3)))
                             for k in CONTROLS}
    return out


def run(folder,out):
    check()
    assert sha256(files(folder,"H1")[0].read_bytes()).hexdigest()==SOURCE
    ts,p,v=read("H1",folder)
    t,paths=daily(ts,p)
    vt,volume=daily(ts,v)
    np.testing.assert_array_equal(t,vt)
    ix=cohort(t)
    y=paths[ix+1,-1]>paths[ix,-1]
    when=t[ix+1]
    z=strength(paths,ix)
    data=base_twin.encode(t,paths,ix,volume)
    inp={k:data[k] for k in ("daily","compass","additive")}
    availability=int(inp["additive"][when>=int(np.datetime64("2017","s").astype(int)),-1].sum())
    all_preds={k:[] for k in ("constant",*inp,"palimpsest","quiet","shuffled")}
    all_t=[];all_y=[];all_prior=[];folds={}
    for year in range(2017,2022):
        a,b=[int(np.datetime64(str(v),"s").astype(int)) for v in (year,year+1)]
        train=when<a-20*DAY
        score=(when>=a)&(when<b)
        assert when[train].max()+20*DAY<when[score].min() and when[score].max()<END
        prior=float(y[train].mean())
        pp={"constant":np.full(score.sum(),prior)}
        for k,f in inp.items():
            pp[k]=ridge(f[train],f[score],y[train])
        extra,neff=weighted(inp["additive"],y,when,z,train,score)
        pp.update(extra)
        # Each annual score is descriptive; only the pooled comparison bootstraps.
        folds[str(year)]={"n":int(score.sum()),"train_n":int(train.sum()),"prior":prior,
            "last_training_label":int(when[train].max()),"effective_n":neff,
            "scores":{k:dict(ba=float(ba(confusion(y[score],p,prior).sum(0))),brier=float(np.mean((p-y[score])**2)))
                      for k,p in pp.items()}}
        all_t.append(when[score]);all_y.append(y[score]);all_prior.append(np.full(score.sum(),prior))
        for k,p in pp.items():
            all_preds[k].append(p)
    when,y,p0=map(np.concatenate,(all_t,all_y,all_prior))
    pp={k:np.concatenate(p) for k,p in all_preds.items()}
    from research.s3r_d1.anchormark_d1 import record
    frozen,_=record(Path("."),38)
    assert len(when)==1826
    for key,v in (("t",when),("y",y),("prior",p0),("additive",pp["additive"])):
        np.testing.assert_array_equal(v,frozen[key])
    joined=report(when,y,p0,pp)
    wins={k:sum(f["scores"]["palimpsest"]["ba"]>f["scores"][k]["ba"] for f in folds.values())
          for k in CONTROLS}
    joined["years_positive"]=wins
    dif={k:(p>p0)!=(pp["additive"]>p0) for k,p in pp.items()}
    joined["decisions_changed"]={k:int(c.sum()) for k,c in dif.items()}
    joined["absolute_delta_bound"]=float(.5*(dif["palimpsest"][y].mean()+dif["palimpsest"][~y].mean()))
    joined["passes"]=bool(min(wins.values())>=4 and all(v["lower_corrected"]>0 for v in joined["paired_month"].values()))
    proof={"t":when,"y":y,"prior":p0,**pp}
    h=sha256()
    for k,v in proof.items():
        h.update(k.encode());h.update(v.tobytes())
    metrics=dict(protocol=PROTOCOL,source_sha256=SOURCE,numpy=np.__version__,available=availability,folds=folds,pooled=joined,
                 implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
                 predictions_content_sha256=h.hexdigest())
    out.mkdir(parents=True,exist_ok=True)
    np.savez_compressed(out/"private_predictions.npz",**proof)
    (out/"metrics.json").write_text(json.dumps(metrics,indent=2,sort_keys=True)+"\n")
    print(json.dumps(joined,sort_keys=True))


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--data",type=Path,default=Path("input"))
    p.add_argument("--out",type=Path,required=True)
    cli=p.parse_args()
    run(cli.data,cli.out)

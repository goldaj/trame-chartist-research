"""CROSSCUT-D1: richer simultaneous context via pairwise token products."""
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

PROTOCOL="1bfdd8f2907cb95b4f40131a8f7ea0a7a2bc4279"
CONTROLS=("additive","turned","linear")


def align(t):
    want=t-7*DAY
    pos=np.minimum(np.searchsorted(t,want),len(t)-1)
    return pos,t[pos]==want


def designs(train,x,past,valid):
    mean=train.mean(0)
    scale=np.maximum(1.,train.std(0))
    u=(x-mean)/scale
    v=(past-mean)/scale
    a,b=np.triu_indices(x.shape[1],1)
    same=np.where(valid[:,None],u[:,a]*u[:,b],0.)
    lag=np.where(valid[:,None],.5*(u[:,a]*v[:,b]+v[:,a]*u[:,b]),0.)
    short=np.c_[x,u*u]
    return {"crosscut":np.c_[short,same],"turned":np.c_[short,lag],"linear":short}


def check():
    base_twin.check()
    v=np.array([[-1,-1],[-1,1],[1,-1],[1,1]],float)
    y=v[:,0]==v[:,1]
    d=designs(v,v,v,np.ones(4,bool))
    assert d["linear"].shape[1]==4 and d["crosscut"].shape[1]==5
    np.testing.assert_array_equal(ridge(d["linear"],d["linear"],y),.5)
    np.testing.assert_array_equal(ridge(d["crosscut"],d["crosscut"],y)>.5,y)
    t=np.arange(20)*DAY
    pos,ok=align(t)
    assert not ok[:7].any() and np.all(pos[7:]==np.arange(13))
    z=np.tile(v,(5,1))
    first=designs(z[:8],z,z[pos],ok)
    z[12:]*=30
    for k,b in designs(z[:8],z,z[pos],ok).items():
        np.testing.assert_array_equal(first[k][:12],b[:12])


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
        out["paired_month"]={k:dict(ci95=np.quantile(boot["crosscut"]-boot[k],[.025,.975]).tolist(),
                                    lower_corrected=float(np.quantile(boot["crosscut"]-boot[k],.05/3)))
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
    data=base_twin.encode(t,paths,ix,volume)
    inp={k:data[k] for k in ("additive","daily","compass")}
    pos,ok=align(when)
    xx=inp["additive"]
    availability=int(inp["additive"][when>=int(np.datetime64("2017","s").astype(int)),-1].sum())
    all_preds={k:[] for k in ("constant",*inp,"crosscut","turned","linear")}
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
        train_d=designs(xx[train],xx[train],xx[pos[train]],ok[train])
        eval_d=designs(xx[train],xx[score],xx[pos[score]],ok[score])
        pp.update({k:ridge(v,eval_d[k],y[train]) for k,v in train_d.items()})
        ranks={k:int(np.linalg.matrix_rank(v-v.mean(0))) for k,v in train_d.items()}
        # Each annual score is descriptive; only the pooled comparison bootstraps.
        folds[str(year)]={"n":int(score.sum()),"train_n":int(train.sum()),"prior":prior,
            "last_training_label":int(when[train].max()),"effective_train_rank":ranks,
            "scores":{k:dict(ba=float(ba(confusion(y[score],p,prior).sum(0))),brier=float(np.mean((p-y[score])**2)))
                      for k,p in pp.items()}}
        all_t.append(when[score]);all_y.append(y[score]);all_prior.append(np.full(score.sum(),prior))
        for k,p in pp.items():
            all_preds[k].append(p)
    when,y,p0=map(np.concatenate,(all_t,all_y,all_prior))
    pp={k:np.concatenate(p) for k,p in all_preds.items()}
    assert len(when)==1826
    from research.s3r_d1.anchormark_d1 import record
    frozen,_=record(Path("."),38)
    for k,v in (("t",when),("y",y),("prior",p0),("additive",pp["additive"])):
        np.testing.assert_array_equal(v,frozen[k])
    joined=report(when,y,p0,pp)
    joined["flips"]={k:int(np.count_nonzero((v>p0)!=(pp["additive"]>p0))) for k,v in pp.items()}
    flips=(pp["crosscut"]>p0)!=(pp["additive"]>p0)
    joined["absolute_delta_bound"]=float(.5*(flips[y].mean()+flips[~y].mean()))
    wins={k:sum(f["scores"]["crosscut"]["ba"]>f["scores"][k]["ba"] for f in folds.values())
          for k in CONTROLS}
    joined["years_positive"]=wins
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

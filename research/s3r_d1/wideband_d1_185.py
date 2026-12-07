"""WIDEBAND: fixed nonlinear feature map and capacity-matched duplicates."""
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

PROTOCOL="40ad6404be02e07a8c43cbeef3d3379d670bd12d"
CONTROLS=("additive","compact","duplicate")



W=np.random.default_rng(20261207).normal(size=(14,64))/np.sqrt(14.)


def bank(x,trial):
    mu=x.mean(0)
    std=np.maximum(x.std(0),1e-8)
    def expansion(z):
        f=np.clip((z-mu)/std,-4.,4.)@W
        compact=np.c_[np.sin(f[:,:8]),np.cos(f[:,:8])]/np.sqrt(8.)
        wide=np.c_[np.sin(f),np.cos(f)]/8.
        return dict(wideband=np.c_[z,wide],compact=np.c_[z,compact],
                    duplicate=np.c_[z,np.tile(compact,(1,8))/np.sqrt(8.)])
    return expansion(x),expansion(trial)


def check():
    base_twin.check()
    rng=np.random.default_rng(15)
    x=rng.normal(size=(100,14))
    u=rng.normal(size=(12,14))
    train,test=bank(x,u)
    u[1:]*=30
    new,trial=bank(x,u)
    y=x[:,0]>.25
    for k in train:
        np.testing.assert_array_equal(new[k],train[k])
        np.testing.assert_array_equal(test[k][0],trial[k][0])
    np.testing.assert_allclose(ridge(train["compact"],test["compact"],y),
                               ridge(train["duplicate"],test["duplicate"],y),rtol=0,atol=1e-12)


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
        out["paired_month"]={k:dict(ci95=np.quantile(boot["wideband"]-boot[k],[.025,.975]).tolist(),
                                    lower_corrected=float(np.quantile(boot["wideband"]-boot[k],.05/3)))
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
    inp={k:v for k,v in base_twin.encode(t,paths,ix,volume).items() if k in ("additive","daily","compass")}
    all_preds={k:[] for k in ("constant",*inp,"wideband","compact","duplicate")}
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
        x,z=bank(inp["additive"][train],inp["additive"][score])
        for k in x:
            pp[k]=ridge(x[k],z[k],y[train])
        np.testing.assert_allclose(pp["compact"],pp["duplicate"],atol=1e-12,rtol=0)
        np.testing.assert_array_equal(pp["compact"]>prior,pp["duplicate"]>prior)
        # Each annual score is descriptive; only the pooled comparison bootstraps.
        folds[str(year)]={"n":int(score.sum()),"train_n":int(train.sum()),"prior":prior,
            "last_training_label":int(when[train].max()),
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
    wins={k:sum(f["scores"]["wideband"]["ba"]>f["scores"][k]["ba"] for f in folds.values())
          for k in CONTROLS}
    c=(pp["wideband"]>p0)!=(pp["additive"]>p0)
    joined["absolute_delta_bound"]=float(.5*(c[y].mean()+c[~y].mean()))
    joined["years_positive"]=wins
    joined["passes"]=bool(min(wins.values())>=4 and all(v["lower_corrected"]>0 for v in joined["paired_month"].values()))
    proof={"t":when,"y":y,"prior":p0,**pp}
    h=sha256()
    for k,v in proof.items():
        h.update(k.encode());h.update(v.tobytes())
    metrics=dict(protocol=PROTOCOL,source_sha256=SOURCE,numpy=np.__version__,added_fields=dict(wideband=128,compact=16,duplicate=128),random_features_sha256=sha256(W.tobytes()).hexdigest(),folds=folds,pooled=joined,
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

"""PARALLAX: distance of current close from a fitted prior trend."""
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

PROTOCOL="bec07588e2944908ecfeb84b6ea19d57c4734e2b"
CONTROLS=("additive","flat","reverse")


def features(t,p,ix,w):
    offsets=np.arange(-w,0)
    expected=t[ix,None]+DAY*offsets
    j=np.minimum(np.searchsorted(t,expected),len(t)-1)
    ok=np.all(t[j]==expected,axis=1)
    old=p[j]
    cur=p[ix]
    x=offsets-offsets.mean()
    ret={}
    for k,q in (("parallax",old),("flat",old),("reverse",old[:,::-1])):
        mean=q.mean(1)
        slope=np.zeros(len(q)) if k=="flat" else q@x/np.sum(x*x)
        e=q-mean[:,None]-slope[:,None]*x
        now=cur-mean+slope*offsets.mean()
        rank=np.sign((now[:,None]-e).round(12)).mean(1)
        val=np.tanh(now/np.maximum(1e-6,np.sqrt((e*e).mean(1))))
        ret[k]=np.where(ok[:,None],np.c_[rank,val],0.)
    return ret


def encode(t,path,ix,vol):
    data=base_twin.encode(t,path,ix,vol)
    logp=np.log(path[:,-1])
    add=data["additive"]
    a,b=[features(t,logp,ix,w) for w in (14,60)]
    return {k:data[k] for k in ("daily","compass","additive")}|{
        **{k:np.c_[add,a[k],b[k]] for k in a},
        "lean":np.c_[add,a["parallax"]]}


def check():
    base_twin.check()
    t=np.arange(80)*DAY
    p=np.arange(80,dtype=float)*.02
    i=np.array([75])
    a=features(t,p,i,60)
    np.testing.assert_allclose(a["parallax"],0.,atol=1e-9)
    assert a["flat"][0,0]>0
    p[76:]+=8
    for k,v in features(t,p,i,60).items():
        np.testing.assert_array_equal(v,a[k])
    for k,v in features(t,p+7,i,60).items():
        np.testing.assert_allclose(v,a[k],atol=1e-8)
    ok=np.arange(80)!=45
    for v in features(t[ok],p[ok],np.array([74]),60).values():
        np.testing.assert_array_equal(v,0.)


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
        out["paired_month"]={k:dict(ci95=np.quantile(boot["parallax"]-boot[k],[.025,.975]).tolist(),
                                    lower_corrected=float(np.quantile(boot["parallax"]-boot[k],.05/3)))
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
    inp=encode(t,paths,ix,volume)
    availability=int(inp["additive"][when>=int(np.datetime64("2017","s").astype(int)),-1].sum())
    all_preds={k:[] for k in ("constant",*inp)}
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
    joined=report(when,y,p0,pp)
    wins={k:sum(f["scores"]["parallax"]["ba"]>f["scores"][k]["ba"] for f in folds.values())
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

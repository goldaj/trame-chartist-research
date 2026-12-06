"""CROSSMASK: separate H1 transfer from availability and training coverage."""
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

from research.s3r_exotic.dr8 import cohort as cohort_h
from research.s3r_exotic.orbit import fields

from research.s3r_d1.crosslevel import hourly_causal,join_day,check as check_cross
from research.s3r_d1.anchormark_d1 import record

PROTOCOL="5cf71b0f8ce1faf5500111089888e23c90e5d41a"
CONTRASTS=(("mask","additive"),("crosslevel","mask"),("transfer_subset","plain_subset"))


def fit_active(add,z,train,score,y):
    available=z[:,-1].astype(bool)
    mask=np.c_[add,available]
    model=np.c_[add,z[:,:-1]]
    f=lambda data,on: ridge(data[on],data[score],y[on])
    plain=f(add,train&available)
    transfer=f(model,train&available)
    return dict(mask=f(mask,train),plain_subset=plain,transfer_subset=np.where(available[score],transfer,plain))


def check():
    check_cross()
    t=np.arange(20)
    vals=np.c_[t,t**2]
    masked=np.c_[np.sin(t),t%2==0]
    train=t<14
    score=t>=14
    y=t%3==0
    a=fit_active(vals,masked,train,score,y)
    absent=masked[score,-1]==0
    np.testing.assert_array_equal(a["transfer_subset"][absent],a["plain_subset"][absent])
    y[score]=~y[score]
    for k,out in fit_active(vals,masked,train,score,y).items():
        np.testing.assert_array_equal(a[k],out)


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
        out["paired_month"]={u+"_minus_"+v:dict(ci95=np.quantile(boot[u]-boot[v],[.025,.975]).tolist(),
                  adjusted=np.quantile(boot[u]-boot[v],[.05/6,1-.05/6]).tolist())
                  for u,v in CONTRASTS}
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
    core=base_twin.encode(t,paths,ix,volume)
    u,h,s,cutoffs=hourly_causal(ts,p,v)
    add=core["additive"]
    extra=join_day(t[ix],u,h,s)
    inp={"additive":add,"crosslevel":np.c_[add,extra["crosslevel"]]}
    availability=int(inp["crosslevel"][when>=int(np.datetime64("2017","s").astype(int)),-1].sum())
    all_preds={k:[] for k in ("constant",*inp,"mask","plain_subset","transfer_subset")}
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
        pp.update(fit_active(add,extra["crosslevel"],train,score,y))
        # Each annual score is descriptive; only the pooled comparison bootstraps.
        folds[str(year)]={"n":int(score.sum()),"train_n":int(train.sum()),"prior":prior,
            "last_training_label":int(when[train].max()),"matched_training_n":int((train&extra["crosslevel"][:,-1].astype(bool)).sum()),
            "scores":{k:dict(ba=float(ba(confusion(y[score],p,prior).sum(0))),brier=float(np.mean((p-y[score])**2)))
                      for k,p in pp.items()}}
        all_t.append(when[score]);all_y.append(y[score]);all_prior.append(np.full(score.sum(),prior))
        for k,p in pp.items():
            all_preds[k].append(p)
    when,y,p0=map(np.concatenate,(all_t,all_y,all_prior))
    pp={k:np.concatenate(p) for k,p in all_preds.items()}
    joined=report(when,y,p0,pp)
    original,upstream=record(Path("."),51)
    for k,local in (("t",when),("y",y),("prior",p0),("additive",pp["additive"]),("crosslevel",pp["crosslevel"])):
        np.testing.assert_array_equal(original[k],local)
    proof={"t":when,"y":y,"prior":p0,**pp}
    h=sha256()
    for k,v in proof.items():
        h.update(k.encode());h.update(v.tobytes())
    metrics=dict(protocol=PROTOCOL,source_sha256=SOURCE,numpy=np.__version__,available=availability,upstream_content_sha256=upstream,hourly_cutoffs=cutoffs,folds=folds,pooled=joined,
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

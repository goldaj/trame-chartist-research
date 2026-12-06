"""CROSSLEVEL: strictly chronological H1-to-D1 transfer."""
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

PROTOCOL="6b6afd9e65f6aa0bd726d793bab21a51e4247978"
CONTROLS=("additive","shift","signed")


def hourly_causal(ts,p,v):
    j,k,has=cohort_h(ts,p,v)
    j,k=j[has],k[has]
    origin=ts[j]+H1
    tgt=ts[k]+H1
    close_seq=np.log(p[j[:,None]+np.arange(-20,1)])
    ret=1e4*np.diff(close_seq,axis=1)
    x=fields(ret,4)
    y=p[k]>p[j]
    sample=np.full(len(j),np.nan)
    cutoffs={}
    for year in range(2014,2022):
        a,b=[int(np.datetime64(str(v),"s").astype(int)) for v in (year,year+1)]
        train=tgt<a-20*H1
        score=(origin>=a)&(origin<b)
        if not score.any():
            continue
        assert tgt[train].max()+20*H1<origin[score].min() and not (train&score).any()
        sample[score]=ridge(x[train],x[score],y[train])-y[train].mean()
        cutoffs[str(year)]={"hourly_train_n":int(train.sum()),"last_hourly_label":int(tgt[train].max()),
                            "first_hourly_origin":int(origin[score].min())}
    return origin,sample,.1*np.sign(ret[:,-1]),cutoffs


def summaries(x):
    first=x[:,:6].mean(1)
    last=x[:,-6:].mean(1)
    return np.c_[x[:,-1],last,x.mean(1),last-first]


def join_day(t,u,h,sgn):
    wanted=t[:,None]-H1*np.arange(23,-1,-1)
    z=np.minimum(np.searchsorted(u,wanted),len(u)-1)
    a=h[z]
    ok=((u[z]==wanted)&np.isfinite(a)).all(1)
    arms={"crosslevel":a,"shift":np.roll(a,6,axis=1),"signed":sgn[z]}
    return {k:np.c_[summaries(np.where(ok[:,None],v,0.)),ok] for k,v in arms.items()}


def check():
    base_twin.check()
    u=np.arange(1,51)*H1
    x=np.arange(1,51,dtype=float)
    a=join_day(np.array([DAY]),u,x,x)
    np.testing.assert_array_equal(a["crosslevel"],[[24.,21.5,12.5,18.,1.]])
    x[24:]*=40.
    b=join_day(np.array([DAY]),u,x,x)
    for k in a:
        np.testing.assert_array_equal(a[k],b[k])
    keep=u!=6*H1
    assert all(not z.any() for z in join_day(np.array([DAY]),u[keep],x[keep],x[keep]).values())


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
        out["paired_month"]={k:dict(ci95=np.quantile(boot["crosslevel"]-boot[k],[.025,.975]).tolist(),
                                    lower_corrected=float(np.quantile(boot["crosslevel"]-boot[k],.05/3)))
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
    core=base_twin.encode(t,paths,ix,volume)
    u,h,s,cutoffs=hourly_causal(ts,p,v)
    add=core["additive"]
    extra=join_day(t[ix],u,h,s)
    inp={k:core[k] for k in ("daily","compass","additive")}|{k:np.c_[add,x] for k,x in extra.items()}
    availability=int(inp["crosslevel"][when>=int(np.datetime64("2017","s").astype(int)),-1].sum())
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
    wins={k:sum(f["scores"]["crosslevel"]["ba"]>f["scores"][k]["ba"] for f in folds.values())
          for k in CONTROLS}
    joined["years_positive"]=wins
    joined["passes"]=bool(min(wins.values())>=4 and all(v["lower_corrected"]>0 for v in joined["paired_month"].values()))
    proof={"t":when,"y":y,"prior":p0,**pp}
    h=sha256()
    for k,v in proof.items():
        h.update(k.encode());h.update(v.tobytes())
    metrics=dict(protocol=PROTOCOL,source_sha256=SOURCE,numpy=np.__version__,available=availability,hourly_cutoffs=cutoffs,folds=folds,pooled=joined,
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

"""DAYSHIFT: compare local to fixed UTC weekday clocks."""
import argparse
from datetime import datetime,timezone
from zoneinfo import ZoneInfo,TZPATH
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.s3r_exotic.dr8 import H1,SOURCE,month,confusion,ba
from research.s3r_d1.compass_d1 import END
from research.s3r_exotic.reckon import record

PROTOCOL="25ed702e8d965bded33d2702931a5da0ac80f87d"
ZONES=("Europe/London","America/New_York")
LONDON,NEW_YORK=(ZoneInfo(k) for k in ZONES)
CONTROLS=("additive","utc","delayed")


def overlay(x,q,train,score,eligible,y):
    base=q[score].copy()
    a=train&eligible
    b=score&eligible
    if a.sum()<720 or not b.any():
        return base
    scale=np.maximum(1.,x[a].std(0))
    mean=x[a].mean(0)
    design=(x[a]-mean)/scale
    fit=np.linalg.solve(design.T@design/a.sum()+.1*np.eye(x.shape[1]),design.T@(y[a]-q[a])/a.sum())
    z=(x[b]-mean)/scale
    base[eligible[score]]=np.clip(q[b]+.5*(z@fit),0,1)
    return base


def check():

    t=np.arange(102)
    x=np.c_[np.sin(t),np.cos(t)]
    q=.5+np.sin(t)*.05
    y=t%3==0
    use=t!=101
    p=overlay(x,q,t<95,t>=95,use,y)
    assert p[-1]==q[-1]
    y[95:]=~y[95:]
    np.testing.assert_array_equal(p,overlay(x,q,t<95,t>=95,use,y))
    np.testing.assert_array_equal(q[95:],overlay(x,q,t<10,t>=95,use,y))


def label(t,shift=0,fixed=False):
    a=datetime.fromtimestamp(int(t),timezone.utc)
    if fixed:
        return (a.weekday()<5 and 9<=a.hour<12,
                a.weekday()<5 and 14<=a.hour<17)
    b=a.astimezone(LONDON)
    c=a.astimezone(NEW_YORK)
    return tuple(d.weekday()<5 and 9+shift<=d.hour<12+shift for d in (b,c))


def arms(t,p,prior):
    now=np.round(p-prior,12)
    out={}
    for name,args in (("dayshift",{}),("utc",{"fixed":True}),("delayed",{"shift":3})):
        gate=np.asarray([label(a,**args) for a in t],dtype=float)
        out[name]=np.c_[gate,gate*now[:,None]]
    return out,np.ones(len(t),bool)


def check_arms():
    def t(s):
        return int(datetime.fromisoformat(s+"+00:00").timestamp())
    assert label(t("2019-01-21T14:00"))==(False,True)
    assert label(t("2019-07-22T13:00"))==(False,True)
    assert label(t("2019-07-22T13:00"),fixed=True)==(False,False)
    assert label(t("2019-07-22T08:00"))==(True,False)
    assert label(t("2019-07-21T08:00"))==(False,False)
    h=np.array([t("2019-07-22T08:00"),t("2019-07-22T09:00")])
    a,_=arms(h,np.array([.56,.40]),np.array([.52,.52]))
    b,_=arms(h,np.array([.56,.70]),np.array([.52,.52]))
    for k in a:
        np.testing.assert_array_equal(a[k][0],b[k][0])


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
    out["paired_month"]={k:dict(delta=score["dayshift"]["ba"]-score[k]["ba"],
          ci95=np.quantile(boot["dayshift"]-boot[k],[.025,.975]).tolist(),
          lower_corrected=float(np.quantile(boot["dayshift"]-boot[k],.05/3)))
          for k in CONTROLS}
    return out


def run(out,root):
    check()
    check_arms()
    stored,orig_hash=record(root,54)
    when,full_y,p_all,base=(stored[k] for k in ("t","y","prior","cut"))
    assert len(when)==43800 and when.max()<END
    inp,eligible=arms(when-H1,base,p_all)
    adjust=np.zeros(len(when),dtype=bool)
    all_preds={k:[] for k in ("constant","additive",*inp)}
    all_t=[];all_y=[];all_prior=[];folds={}
    for ym in np.unique(month(when)):
        a,b=[int(v.astype("datetime64[s]").astype(int)) for v in (ym,ym+1)]
        train=when<a-20*H1
        score=(when>=a)&(when<b)
        n=int((train&eligible).sum())
        if n>=720:
            adjust |= score&eligible
        prior=p_all[score]
        pp={"constant":prior.copy(),"additive":base[score]}
        for k,f in inp.items():
            pp[k]=overlay(f,base,train,score,eligible,full_y)
        # Each monthly score is descriptive; only the pooled comparison bootstraps.
        folds[str(ym)]={"n":int(score.sum()),"train_n":int(train.sum()),"prior":float(prior[0]),"matched_training_n":n,"matched_test_n":int((score&eligible).sum()),
            "last_calibration_label":int(when[train].max()) if train.any() else None,
            "scores":{k:dict(ba=float(ba(confusion(full_y[score],p,prior).sum(0))),brier=float(np.mean((p-full_y[score])**2)))
                      for k,p in pp.items()}}
        all_t.append(when[score]);all_y.append(full_y[score]);all_prior.append(prior)
        for k,p in pp.items():
            all_preds[k].append(p)
    when,y,p0=map(np.concatenate,(all_t,all_y,all_prior))
    pp={k:np.concatenate(p) for k,p in all_preds.items()}
    joined=report(when,y,p0,pp)
    focused=report(when[adjust],y[adjust],p0[adjust],{k:v[adjust] for k,v in pp.items()}) if adjust.any() else dict(n=0)
    for k in inp:
        np.testing.assert_array_equal(pp[k][~adjust],pp["additive"][~adjust])
    yearly=when.astype("datetime64[s]").astype("datetime64[Y]")
    wins={k:0 for k in CONTROLS}
    for v in np.unique(yearly):
        ix=yearly==v
        base_y=ba(confusion(y[ix],pp["dayshift"][ix],p0[ix]).sum(0))
        for k in CONTROLS:
            wins[k]+=bool(base_y>ba(confusion(y[ix],pp[k][ix],p0[ix]).sum(0)))
    joined["years_positive"]=wins
    joined["decisions_changed"]={k:int(np.count_nonzero((v>p0)!=(pp["additive"]>p0))) for k,v in pp.items()}
    joined["passes"]=bool(min(wins.values())>=4 and all(v["lower_corrected"]>0 for v in joined["paired_month"].values()))
    proof={"t":when,"y":y,"prior":p0,"adjustable":adjust,**pp}
    h=sha256()
    for k,v in proof.items():
        h.update(k.encode());h.update(v.tobytes())
    metrics=dict(protocol=PROTOCOL,source_sha256=SOURCE,numpy=np.__version__,upstream_content_sha256=orig_hash,folds=folds,pooled=joined,adjustable=focused,n_eligible=int(eligible.sum()),
                 implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
                 predictions_content_sha256=h.hexdigest())
    metrics["tzif_sha256"]={k:sha256(next(Path(d,k) for d in TZPATH if Path(d,k).is_file()).read_bytes()).hexdigest() for k in ZONES}
    metrics["coverage"]={k:a[:,:2].sum(0).astype(int).tolist() for k,a in inp.items()}
    metrics["differ_utc"]=(inp["dayshift"][:,:2]!=inp["utc"][:,:2]).sum(0).astype(int).tolist()
    out.mkdir(parents=True,exist_ok=True)
    np.savez_compressed(out/"private_predictions.npz",**proof)
    (out/"metrics.json").write_text(json.dumps(metrics,indent=2,sort_keys=True)+"\n")
    print(json.dumps(dict(pooled=joined,adjustable=focused,n_eligible=int(eligible.sum())),sort_keys=True))


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--out",type=Path,required=True)
    p.add_argument("--root",type=Path,default=Path("."))
    cli=p.parse_args()
    run(cli.out,cli.root)

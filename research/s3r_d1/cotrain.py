"""COTRAIN-D1: venue-native TWIN records with one total weight per day."""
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

from research.s3r_exotic.binance_full import MONTHS,load_month
from research.s3r_exotic.binance_flows import load_flows
from research.s3r_exotic.cotrain import fit

PROTOCOL="e1f91b4a5bb7cdc1624ec50d796570414f3c4ba6"
CONTROLS=("additive","sharedcurve","sharedlabel")


def venue_table(prices,tape):
    ends=np.array(sorted(prices.keys() & tape.keys()),dtype=np.int64)
    t,p=daily(ends-H1,np.array([prices[k] for k in ends]))
    vt,v=daily(ends-H1,np.array([tape[k][0] for k in ends]))
    np.testing.assert_array_equal(t,vt)
    ix=cohort(t)
    return t[ix+1],base_twin.encode(t,p,ix,v)["additive"],p[ix+1,-1]>p[ix,-1]


def pair(t,u,x,y):
    idx=np.minimum(np.searchsorted(u,t),len(u)-1)
    match=u[idx]==t
    return x[idx],y[idx],match


def check():
    base_twin.check()
    rng=np.random.default_rng(42)
    a=rng.standard_normal((144,14))
    y=rng.random(144)>.5
    ok=rng.random(144)>.3
    np.testing.assert_allclose(fit(a,a,y,a,y,ok),ridge(a,a,y),atol=1e-14)
    ends=np.arange(1,29*24+1)*H1
    v={k:float(k+1) for k in ends}
    p={k:(1.,0.,1.,1.) for k in ends}
    t,_,_=venue_table(v,p)
    assert len(t)==8
    p.pop(27*DAY-H1)
    u,_,_=venue_table(v,p)
    assert 27*DAY not in u and len(u)<8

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
        out["paired_month"]={k:dict(ci95=np.quantile(boot["cotrain"]-boot[k],[.025,.975]).tolist(),
                                    lower_corrected=float(np.quantile(boot["cotrain"]-boot[k],.05/3)))
                             for k in CONTROLS}
    return out


def run(folder,out,private):
    check()
    assert sha256(files(folder,"H1")[0].read_bytes()).hexdigest()==SOURCE
    ts,p,v=read("H1",folder)
    t,paths=daily(ts,p)
    vt,volume=daily(ts,v)
    np.testing.assert_array_equal(t,vt)
    ix=cohort(t)
    y=paths[ix+1,-1]>paths[ix,-1]
    when=t[ix+1]
    base=base_twin.encode(t,paths,ix,volume)["additive"]
    bn={}
    sources={}
    for m in MONTHS:
        info,vx=load_month(private,m,False)
        assert not bn.keys() & vx.keys()
        bn.update(vx)
        sources[m]=info["sha256"]
    tape,h,bad=load_flows(private)
    assert h==sources
    t2,x2,y2=venue_table(bn,tape)
    all_preds={k:[] for k in ("constant","additive","cotrain","sharedcurve","sharedlabel")}
    all_t=[];all_y=[];all_prior=[];folds={}
    for year in range(2017,2022):
        a,b=[int(np.datetime64(str(v),"s").astype(int)) for v in (year,year+1)]
        train=when<a-20*DAY
        score=(when>=a)&(when<b)
        assert when[train].max()+20*DAY<when[score].min() and when[score].max()<END
        prior=float(y[train].mean())
        tx,sx,yt=base[train],base[score],y[train]
        alt,yb,ok=pair(when[train],t2,x2,y2)
        pp={"constant":np.full(score.sum(),prior),"additive":ridge(tx,sx,yt),
            "cotrain":fit(tx,sx,yt,alt,yb,ok),"sharedcurve":fit(tx,sx,yt,tx,yb,ok),
            "sharedlabel":fit(tx,sx,yt,alt,yt,ok)}
        # Each annual score is descriptive; only the pooled comparison bootstraps.
        folds[str(year)]={"n":int(score.sum()),"train_n":int(train.sum()),"prior":prior,
            "last_training_label":int(when[train].max()),"matched_training_n":int(ok.sum()),
            "scores":{k:dict(ba=float(ba(confusion(y[score],p,prior).sum(0))),brier=float(np.mean((p-y[score])**2)))
                      for k,p in pp.items()}}
        all_t.append(when[score]);all_y.append(y[score]);all_prior.append(np.full(score.sum(),prior))
        for k,p in pp.items():
            all_preds[k].append(p)
    when,y,p0=map(np.concatenate,(all_t,all_y,all_prior))
    pp={k:np.concatenate(p) for k,p in all_preds.items()}
    joined=report(when,y,p0,pp)
    wins={k:sum(f["scores"]["cotrain"]["ba"]>f["scores"][k]["ba"] for f in folds.values())
          for k in CONTROLS}
    joined["years_positive"]=wins
    joined["passes"]=bool(min(wins.values())>=4 and all(v["lower_corrected"]>0 for v in joined["paired_month"].values()))
    proof={"t":when,"y":y,"prior":p0,**pp}
    h=sha256()
    for k,v in proof.items():
        h.update(k.encode());h.update(v.tobytes())
    metrics=dict(protocol=PROTOCOL,source_sha256=SOURCE,numpy=np.__version__,sources=sources,flow_invalid=bad,folds=folds,pooled=joined,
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
    p.add_argument("--private",type=Path,required=True)
    cli=p.parse_args()
    run(cli.data,cli.out,cli.private)

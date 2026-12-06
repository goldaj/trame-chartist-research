"""DOUBLEMARK-D1: joint venue labels on a single daily training record."""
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
from research.s3r_d1.venue import daily_close

PROTOCOL="acf94eba2ba6b7026a0bfcb12a601adf54dcdb6c"
CONTROLS=("additive","turned","monthly")


def blend(t,y,markets):
    mask=np.array([v in markets and v-DAY in markets for v in t])
    yb=np.array([markets[v]>markets[v-DAY] for v in t[mask]],dtype=bool)
    bymonth=month(t[mask])
    perm=yb.copy()
    center=yb.astype(float)
    rng=np.random.default_rng(20261206)
    for m in np.unique(bymonth):
        q=bymonth==m
        perm[q]=rng.permutation(yb[q])
        center[q]=yb[q].mean()
        assert np.isclose(perm[q].mean(),center[q].mean())
    result={}
    for k,target,w in (("double",yb,.5),("turned",perm,.5),("monthly",center,.5),("lean",yb,.25)):
        z=y.astype(float).copy()
        z[mask]=(1.-w)*z[mask]+w*target
        result[k]=z
    return result,int(mask.sum())


def check():
    base_twin.check()
    v={k*DAY:float(x) for k,x in ((1,1),(2,2),(4,1),(5,1))}
    t=np.arange(1,7)*DAY
    y=np.array([1,0,1,1,0,1],dtype=bool)
    a,n=blend(t,y,v)
    assert n==2
    np.testing.assert_array_equal(a["double"],[1,.5,1,1,0,1])
    v[7*DAY]=1.
    b,_=blend(t,y,v)
    for k in a:
        np.testing.assert_array_equal(a[k],b[k])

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
        out["paired_month"]={k:dict(ci95=np.quantile(boot["double"]-boot[k],[.025,.975]).tolist(),
                                    lower_corrected=float(np.quantile(boot["double"]-boot[k],.05/3)))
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
    native=daily_close(bn)
    all_preds={k:[] for k in ("constant","additive","double","turned","monthly","lean")}
    all_t=[];all_y=[];all_prior=[];folds={}
    for year in range(2017,2022):
        a,b=[int(np.datetime64(str(v),"s").astype(int)) for v in (year,year+1)]
        train=when<a-20*DAY
        score=(when>=a)&(when<b)
        assert when[train].max()+20*DAY<when[score].min() and when[score].max()<END
        prior=float(y[train].mean())
        labels,coverage=blend(when[train],y[train],native)
        pp={"constant":np.full(score.sum(),prior),"additive":ridge(base[train],base[score],y[train])}
        for k,yy in labels.items():
            pp[k]=ridge(base[train],base[score],yy)
        # Each annual score is descriptive; only the pooled comparison bootstraps.
        folds[str(year)]={"n":int(score.sum()),"train_n":int(train.sum()),"prior":prior,
            "last_training_label":int(when[train].max()),"matched_training_n":coverage,
            "scores":{k:dict(ba=float(ba(confusion(y[score],p,prior).sum(0))),brier=float(np.mean((p-y[score])**2)))
                      for k,p in pp.items()}}
        all_t.append(when[score]);all_y.append(y[score]);all_prior.append(np.full(score.sum(),prior))
        for k,p in pp.items():
            all_preds[k].append(p)
    when,y,p0=map(np.concatenate,(all_t,all_y,all_prior))
    pp={k:np.concatenate(p) for k,p in all_preds.items()}
    joined=report(when,y,p0,pp)
    wins={k:sum(f["scores"]["double"]["ba"]>f["scores"][k]["ba"] for f in folds.values())
          for k in CONTROLS}
    joined["years_positive"]=wins
    joined["passes"]=bool(min(wins.values())>=4 and all(v["lower_corrected"]>0 for v in joined["paired_month"].values()))
    proof={"t":when,"y":y,"prior":p0,**pp}
    h=sha256()
    for k,v in proof.items():
        h.update(k.encode());h.update(v.tobytes())
    metrics=dict(protocol=PROTOCOL,source_sha256=SOURCE,numpy=np.__version__,sources=sources,folds=folds,pooled=joined,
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

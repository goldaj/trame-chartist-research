"""DSTBRIDGE: London and New York civil-hour handoff."""
import argparse
from datetime import datetime, UTC
from zoneinfo import ZoneInfo
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.s3r_exotic.dr8 import H1,SOURCE,read,files,month,confusion,ba
from research.s3r_exotic.orbit import ridge
from research.s3r_d1.compass_d1 import daily,cohort,encode as original,DAY,END
from research.s3r_d1.quarter import check as check_base

from research.s3r_d1 import twin as base_twin

PROTOCOL="80a4555d1abd87d029f8f71026dcfc685332d095"
CONTROLS=("additive","winter","summer")


def glyph(z,l,n):
    a=(z*l).sum(1)
    b=(z*n).sum(1)
    return np.c_[a,b,b-a,a*b]


def masks(t):
    hour=np.arange(1,25)
    dates=[[datetime.fromtimestamp(int(d)+(int(h)-24)*H1,tz=UTC) for h in hour] for d in t]
    def civil(zone,a,b):
        z=ZoneInfo(zone)
        return np.array([[a<d.astimezone(z).hour<=b for d in row] for row in dates],dtype=bool)
    l=civil("Europe/London",8,12)
    n=civil("America/New_York",9,13)
    assert np.all(l.sum(1)==4) and np.all(n.sum(1)==4)
    winter=((hour>8)&(hour<=12),(hour>14)&(hour<=18))
    summer=((hour>7)&(hour<=11),(hour>13)&(hour<=17))
    different=~(((l==winter[0]).all(1)&(n==winter[1]).all(1))|((l==summer[0]).all(1)&(n==summer[1]).all(1)))
    return (l,n),winter,summer,different


def arms(t,paths,ix):
    assert np.all(t[ix]-t[ix-1]==DAY)
    values=np.c_[paths[ix-1,-1],paths[ix]]
    r=np.round(np.diff(np.log(values),axis=1),12)
    z=r/np.maximum(np.abs(r).sum(1,keepdims=True),1e-12)
    civil,winter,summer,different=masks(t[ix])
    return dict(dstbridge=glyph(z,*civil),winter=glyph(z,*winter),
                summer=glyph(z,*summer)),different


def check():
    base_twin.check()
    ts=np.array(["2021-01-21","2021-07-21","2021-03-16"],dtype="datetime64[s]").astype(int)
    (l,n),w,s,d=masks(ts)
    np.testing.assert_array_equal(l,np.array([w[0],s[0],w[0]]))
    np.testing.assert_array_equal(n,np.array([w[1],s[1],s[1]]))
    np.testing.assert_array_equal(d,[False,False,True])
    p=np.exp(np.random.default_rng(42).normal(size=(3,24))*.02)
    t=ts[0]+np.arange(3)*DAY
    ix=np.array([1])
    g,d=arms(t,p,ix)
    p[2]*=30
    v,e=arms(t,p*7,ix)
    np.testing.assert_array_equal(d,e)
    for k in g:
        np.testing.assert_array_equal(g[k],v[k])
    try:
        arms(t+np.array([0,DAY,DAY]),p,ix)
    except AssertionError:
        pass
    else:
        raise AssertionError("gap accepted")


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
        out["paired_month"]={k:dict(ci95=np.quantile(boot["dstbridge"]-boot[k],[.025,.975]).tolist(),
                                    lower_corrected=float(np.quantile(boot["dstbridge"]-boot[k],.05/3)))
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
    extension,different=arms(t,paths,ix)
    for k,v in extension.items():
        inp[k]=np.column_stack((inp["additive"],v))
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
    assert len(when)==1826
    from research.s3r_d1.anchormark_d1 import record
    frozen,_=record(Path("."),38)
    for k,v in (("t",when),("y",y),("prior",p0),("additive",pp["additive"])):
        np.testing.assert_array_equal(v,frozen[k])
    joined=report(when,y,p0,pp)
    joined["flips"]={k:int(np.count_nonzero((v>p0)!=(pp["additive"]>p0))) for k,v in pp.items()}
    wins={k:sum(f["scores"]["dstbridge"]["ba"]>f["scores"][k]["ba"] for f in folds.values())
          for k in CONTROLS}
    c=(pp["dstbridge"]>p0)!=(pp["additive"]>p0)
    joined["absolute_delta_bound"]=float(.5*(c[y].mean()+c[~y].mean()))
    joined["years_positive"]=wins
    joined["passes"]=bool(min(wins.values())>=4 and all(v["lower_corrected"]>0 for v in joined["paired_month"].values()))
    proof={"t":when,"y":y,"prior":p0,**pp}
    h=sha256()
    for k,v in proof.items():
        h.update(k.encode());h.update(v.tobytes())
    metrics=dict(protocol=PROTOCOL,source_sha256=SOURCE,numpy=np.__version__,added_fields=4,origins_matching_neither_fixed_grid=int((different&(t[ix+1]>=int(np.datetime64("2017","s").astype(int)))).sum()),folds=folds,pooled=joined,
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

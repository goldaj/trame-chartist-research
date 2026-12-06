"""BASIS: lagged cross-venue return contrasts at the daily origin."""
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

PROTOCOL="a5931b8a35f53b3343c66cc9c20274bedb219199"
CONTROLS=("same_train","bitstamp","delayed")
LAGS=np.array([0,6,24,72,168])


def returns(t,p):
    grid=t[:,None]-LAGS*H1
    vals=np.array([[p.get(k,np.nan) for k in row] for row in grid])
    ok=(np.isfinite(vals)&(vals>0)).all(1)
    z=np.log(np.where(ok[:,None],vals,1.))
    return z[:,:1]-z[:,1:],ok


def contrast(a,b):
    d=np.abs(a)+np.abs(b)
    return np.divide(b-a,d,out=np.zeros_like(a),where=d>0.)


def arrays(t,bs,bn):
    t=t-H1
    rbs,v0=returns(t,bs)
    rbn,v1=returns(t,bn)
    wbs,w0=returns(t-DAY,bs)
    wbn,w1=returns(t-DAY,bn)
    d=np.abs(rbs).sum(1,keepdims=True)
    return {"basis":contrast(rbs,rbn),"bitstamp":np.divide(rbs,d,out=np.zeros_like(rbs),where=d>0.),
            "delayed":contrast(wbs,wbn)},v0&v1&w0&w1


def check():
    base_twin.check()
    u=np.array([[1.,-2.,0.,1.]])
    np.testing.assert_array_equal(contrast(u,-u),[[-1.,1.,0.,-1.]])
    p={i*H1:float(i+1) for i in range(250)}
    q={k:v**2 for k,v in p.items()}
    at=np.array([230*H1])
    a,m=arrays(at,p,q)
    assert m[0] and np.all(a["basis"]>0)
    q[230*H1]*=200
    b,n=arrays(at,p,q)
    for k in a:
        np.testing.assert_array_equal(a[k],b[k])
    q.pop((229-24)*H1)
    assert not arrays(at,p,q)[1].any()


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
        out["paired_month"]={k:dict(ci95=np.quantile(boot["basis"]-boot[k],[.025,.975]).tolist(),
                                    lower_corrected=float(np.quantile(boot["basis"]-boot[k],.05/3)))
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
    bs=dict(zip(ts+H1,p))
    bn={}
    sources={}
    for m in MONTHS:
        info,vx=load_month(private,m,False)
        assert not bn.keys() & vx.keys()
        bn.update(vx)
        sources[m]=info["sha256"]
    vars,have=arrays(t[ix],bs,bn)
    inp={"same_train":base,**{k:np.c_[base,x] for k,x in vars.items()}}
    all_preds={k:[] for k in ("constant","additive",*inp)}
    all_t=[];all_y=[];all_prior=[];folds={}
    for year in range(2017,2022):
        a,b=[int(np.datetime64(str(v),"s").astype(int)) for v in (year,year+1)]
        train=when<a-20*DAY
        score=(when>=a)&(when<b)
        assert when[train].max()+20*DAY<when[score].min() and when[score].max()<END
        prior=float(y[train].mean())
        full=ridge(base[train],base[score],y[train])
        n=(train&have).sum()
        pp={"constant":np.full(score.sum(),prior),"additive":full}
        for k,f in inp.items():
            overlap=score&have
            z=full.copy()
            if n>=90 and overlap.any():
                z[have[score]]=ridge(f[train&have],f[overlap],y[train&have])
            pp[k]=z
        # Each annual score is descriptive; only the pooled comparison bootstraps.
        folds[str(year)]={"n":int(score.sum()),"train_n":int(train.sum()),"prior":prior,
            "last_training_label":int(when[train].max()),"matched_training_n":int(n),"matched_test_n":int((score&have).sum()),
            "scores":{k:dict(ba=float(ba(confusion(y[score],p,prior).sum(0))),brier=float(np.mean((p-y[score])**2)))
                      for k,p in pp.items()}}
        all_t.append(when[score]);all_y.append(y[score]);all_prior.append(np.full(score.sum(),prior))
        for k,p in pp.items():
            all_preds[k].append(p)
    when,y,p0=map(np.concatenate,(all_t,all_y,all_prior))
    pp={k:np.concatenate(p) for k,p in all_preds.items()}
    joined=report(when,y,p0,pp)
    wins={k:sum(f["scores"]["basis"]["ba"]>f["scores"][k]["ba"] for f in folds.values())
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

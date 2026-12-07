"""RESERVOIR-D1: joint price-volume orthogonal recurrent state."""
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

PROTOCOL="1e7158cee1dd384522f736e8fcd13c535620a337"
CONTROLS=("additive","compact","rotated")


def glyph(u,width):
    rng=np.random.default_rng(20261207)
    q,r=np.linalg.qr(rng.normal(size=(width,width)))
    q*=np.sign(np.diag(r))
    w=rng.normal(0.,.35,size=(2,width))
    z=np.zeros((len(u),width))
    for k in range(u.shape[1]):
        z=np.tanh(.9*z@q+u[:,k]@w)
    return z


def arms(t,paths,volume,ix):
    assert np.all(t[ix]-t[ix-1]==DAY)
    values=np.c_[paths[ix-1,-1],paths[ix]]
    r=np.round(np.diff(np.log(values),axis=1),12)
    v=volume[ix]
    assert np.isfinite(v).all() and (v>=0.).all()
    m=v.mean(1,keepdims=True)
    s=np.abs(r).mean(1,keepdims=True)
    price=np.divide(r,s,out=np.zeros_like(r),where=s>0.)
    activity=np.divide(v,m,out=np.ones_like(v),where=m>0.)-1
    u=np.clip(np.stack((price,activity),axis=2),-3.,3.)
    return dict(reservoir=glyph(u,64),compact=glyph(u,8),
                rotated=glyph(np.roll(u,6,axis=1),64))


def check():
    base_twin.check()
    q=np.zeros((1,24,2))
    np.testing.assert_array_equal(glyph(q,8),np.zeros((1,8)))
    q[0,-2,0]=1.
    assert not np.array_equal(glyph(q,8),glyph(np.roll(q,1,axis=1),8))
    rng=np.random.default_rng(42)
    p=np.exp(rng.normal(size=(11,24))*.02)
    v=np.exp(rng.normal(size=(11,24)))
    t=np.arange(11)*DAY
    ix=np.array([9])
    g=arms(t,p,v,ix)
    p[10]*=30
    v[10]*=20
    for k,w in arms(t,p*7,v*14,ix).items():
        np.testing.assert_allclose(g[k],w,atol=1e-14,rtol=0.)
    try:
        arms(t+np.r_[np.zeros(9,dtype=int),DAY,DAY],p,v,ix)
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
        out["paired_month"]={k:dict(ci95=np.quantile(boot["reservoir"]-boot[k],[.025,.975]).tolist(),
                                    lower_corrected=float(np.quantile(boot["reservoir"]-boot[k],.05/3)))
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
    extension=arms(t,paths,volume,ix)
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
    wins={k:sum(f["scores"]["reservoir"]["ba"]>f["scores"][k]["ba"] for f in folds.values())
          for k in CONTROLS}
    c=(pp["reservoir"]>p0)!=(pp["additive"]>p0)
    joined["absolute_delta_bound"]=float(.5*(c[y].mean()+c[~y].mean()))
    joined["years_positive"]=wins
    joined["passes"]=bool(min(wins.values())>=4 and all(v["lower_corrected"]>0 for v in joined["paired_month"].values()))
    proof={"t":when,"y":y,"prior":p0,**pp}
    h=sha256()
    for k,v in proof.items():
        h.update(k.encode());h.update(v.tobytes())
    metrics=dict(protocol=PROTOCOL,source_sha256=SOURCE,numpy=np.__version__,added_fields={"reservoir":64,"compact":8,"rotated":64},folds=folds,pooled=joined,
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

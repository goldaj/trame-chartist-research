"""RESIDUAL: out-of-fit temporal calibration of TWIN by nested words."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.s3r_exotic.dr8 import H1,SOURCE,read,files,month,confusion,ba
from research.s3r_exotic.orbit import ridge
from research.s3r_d1.compass_d1 import daily,cohort,encode as original,DAY,END
from research.s3r_d1.quarter import check as check_base

from research.s3r_d1 import twin as original_twin



PROTOCOL="8ddd20840e6087ca644b343c49e5183f15b9da19"
CONTROLS=("additive","global","null64")


def codes(x,fit):
    cut=np.quantile(x[fit],np.arange(1,8)/8.,axis=0)
    return (x[:,None,:]>=cut[None,:,:]).sum(1)


def label(digits,k):
    return digits@np.array([k*k,k,1])


def dictionary(d,ok,residual,cal,score,rotate=False):
    base=float(residual[cal].mean())
    yy=np.full(len(residual),np.nan)
    yy[cal]=np.roll(residual[cal],31) if rotate else residual[cal]
    res={"global":np.full(score.sum(),base)}
    use={}
    post=None
    for k in (2,4,8):
        h=label(d//(8//k),k)
        c=np.bincount(h[cal&ok],minlength=k**3)
        w=np.bincount(h[cal&ok],weights=yy[cal&ok],minlength=k**3)
        parent=np.full(k**3,base) if post is None else post[label(np.array(np.unravel_index(np.arange(k**3),(k,k,k))).T//2,k//2)]
        post=(w+8.*parent)/(c+8.)
        res["res"+str(k**3)]=np.where(ok[score],post[h[score]],base)
        use[str(k**3)]=int((c>0).sum())
    return res,use


def predictions(x,ok,y,train,score,t,add):
    ix=np.flatnonzero(train)
    half=(len(ix))//2
    base=ix[:half]
    cal=np.zeros(len(y),bool)
    residual=np.full(len(y),np.nan)
    d=codes(x,base[ok[base]])
    ns=[]
    for block in np.array_split(ix[half:],2):
        fit=train&(t<t[block[0]]-20*DAY)
        assert np.all(t[fit]+20*DAY<t[block[0]])
        p=np.clip(ridge(add[fit],add[block],y[fit]),0,1)
        residual[block]=y[block]-p
        cal[block]=True
        ns.append([int(fit.sum()),len(block)])
    f,u=dictionary(d,ok,residual,cal,score)
    g,_=dictionary(d,ok,residual,cal,score,True)
    p=np.clip(ridge(add[train],add[score],y[train]),0,1)
    return {k:np.clip(p+r,0,1) for k,r in {**f,"null64":g["res64"]}.items()},dict(calibration=ns,observed=u)


def check():
    from research.s3r_d1.lexicon import check as lexcheck
    lexcheck()
    rng=np.random.default_rng(42)
    f=rng.normal(size=(144,3))
    ok=np.ones(len(f),bool)
    y=rng.random(len(f))>.5
    t=np.arange(len(f))*DAY
    tr=np.arange(len(f))<120
    sc=~tr
    p,_=predictions(f,ok,y,tr,sc,t,f)
    y[sc]=~y[sc]
    q,_=predictions(f,ok,y,tr,sc,t,f)
    for k in p:
        np.testing.assert_array_equal(p[k],q[k])
        assert np.all((p[k]>=0)&(p[k]<=1))
    d=np.zeros((8,3),int)
    d[-1]=7
    cal=np.arange(8)<7
    r=np.r_[np.ones(7)*.25,np.nan]
    tab,_=dictionary(d,np.ones(8,bool),r,cal,~cal)
    for v in tab.values():
        np.testing.assert_allclose(v,.25)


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
        out["paired_month"]={k:dict(ci95=np.quantile(boot["res64"]-boot[k],[.025,.975]).tolist(),
                                    lower_corrected=float(np.quantile(boot["res64"]-boot[k],.05/3)))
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
    raw=original_twin.encode(t,paths,ix,volume)
    add=raw["additive"]
    features=add[:,-4:-1]
    ok=add[:,-1].astype(bool)
    inp={"daily":raw["daily"],"compass":raw["compass"],"additive":add,
         "linear":features}
    availability=int(inp["additive"][when>=int(np.datetime64("2017","s").astype(int)),-1].sum())
    all_preds={k:[] for k in ("constant",*inp,"global","res8","res64","res512","null64")}
    all_t=[];all_y=[];all_prior=[];folds={}
    for year in range(2017,2022):
        a,b=[int(np.datetime64(str(v),"s").astype(int)) for v in (year,year+1)]
        train=when<a-20*DAY
        score=(when>=a)&(when<b)
        assert when[train].max()+20*DAY<when[score].min() and when[score].max()<END
        prior=float(y[train].mean())
        pp={"constant":np.full(score.sum(),prior)}
        for k,f in inp.items():
            pp[k]=np.clip(ridge(f[train],f[score],y[train]),0,1)
        tab,occupancy=predictions(features,ok,y,train,score,when,add)
        pp.update(tab)
        # Each annual score is descriptive; only the pooled comparison bootstraps.
        folds[str(year)]={"n":int(score.sum()),"train_n":int(train.sum()),"prior":prior,
            "last_training_label":int(when[train].max()),"occupancy":occupancy,
            "scores":{k:dict(ba=float(ba(confusion(y[score],p,prior).sum(0))),brier=float(np.mean((p-y[score])**2)))
                      for k,p in pp.items()}}
        all_t.append(when[score]);all_y.append(y[score]);all_prior.append(np.full(score.sum(),prior))
        for k,p in pp.items():
            all_preds[k].append(p)
    when,y,p0=map(np.concatenate,(all_t,all_y,all_prior))
    pp={k:np.concatenate(p) for k,p in all_preds.items()}
    joined=report(when,y,p0,pp)
    wins={k:sum(f["scores"]["res64"]["ba"]>f["scores"][k]["ba"] for f in folds.values())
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

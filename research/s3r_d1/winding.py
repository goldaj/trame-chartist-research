"""WINDING: normalized angles around a price-volume center."""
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

PROTOCOL="670fa524af36aa8d58203502ef0be5f24f54ad66"
CONTROLS=("additive","turned","area")


def scale(p):
    z=p-np.median(p,axis=1,keepdims=True)
    s=np.ptp(p,axis=1,keepdims=True)
    return np.round(np.divide(z,s,out=np.zeros_like(z),where=s>0.),10)


def glyph(p,v,area=False):
    x,y=scale(p),scale(v)
    u,w=np.roll(x,-1,axis=1),np.roll(y,-1,axis=1)
    det=x*w-y*u
    dot=x*u+y*w
    if area:
        a=det.copy()
    else:
        degenerate=(x*x+y*y==0.)|(u*u+w*w==0.)|((np.abs(det)<=1e-14)&(dot<0.))
        a=np.where(degenerate,0.,np.arctan2(det,dot))
    return np.c_[a.mean(1),np.abs(a).mean(1)]/(2.*np.pi)


def encode(t,path,ix,vol):
    data=base_twin.encode(t,path,ix,vol)
    q=np.round(1e4*np.diff(np.log(path[ix]),axis=1),8)
    p=np.c_[np.zeros(len(ix)),np.cumsum(q,axis=1)]
    v=vol[ix]
    ok=np.isfinite(v).all(1)&np.all(v>=0.,axis=1)
    v=np.where(ok[:,None],v,0.)
    arms={k:[] for k in ("winding","turned","area")}
    for n in (12,24):
        pp,vv=p[:,-n:],v[:,-n:]
        arms["winding"].append(glyph(pp,vv))
        arms["turned"].append(glyph(pp,np.roll(vv,5,axis=1)))
        arms["area"].append(glyph(pp,vv,True))
    return {k:data[k] for k in ("daily","compass","additive")}|{
        k:np.c_[data["additive"],np.where(ok[:,None],np.column_stack(q),0.)]
        for k,q in arms.items()}


def check():
    base_twin.check()
    x=np.array([[1.,-1.,-1.,1.]])
    y=np.array([[1.,1.,-1.,-1.]])
    a=glyph(x,y)
    np.testing.assert_allclose(a,[[.25,.25]],atol=1e-15)
    np.testing.assert_allclose(glyph(x[:,::-1],y[:,::-1]),[[-.25,.25]],atol=1e-15)
    np.testing.assert_array_equal(glyph(x,x),0.)
    np.testing.assert_array_equal(glyph(x,0*y),0.)
    t=np.arange(26)*DAY
    p=100*np.exp(np.cumsum(np.sin(np.arange(26*24)*.22)*.01)).reshape(26,24)
    vol=3.+np.cos(np.arange(26*24)*.19).reshape(26,24)
    ix=np.array([22])
    a=encode(t,p,ix,vol)
    z=p*7
    z[23:]*=30.
    vv=vol*9
    vv[23:]*=200
    for k,b in encode(t,z,ix,vv).items():
        np.testing.assert_allclose(a[k],b,atol=1e-12)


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
        out["paired_month"]={k:dict(ci95=np.quantile(boot["winding"]-boot[k],[.025,.975]).tolist(),
                                    lower_corrected=float(np.quantile(boot["winding"]-boot[k],.05/3)))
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
    assert len(when)==1826
    from research.s3r_d1.anchormark_d1 import record
    frozen,_=record(Path("."),38)
    for k,v in (("t",when),("y",y),("prior",p0),("additive",pp["additive"])):
        np.testing.assert_array_equal(v,frozen[k])
    joined=report(when,y,p0,pp)
    joined["flips"]={k:int(np.count_nonzero((v>p0)!=(pp["additive"]>p0))) for k,v in pp.items()}
    wins={k:sum(f["scores"]["winding"]["ba"]>f["scores"][k]["ba"] for f in folds.values())
          for k in CONTROLS}
    c=(pp["winding"]>p0)!=(pp["additive"]>p0)
    joined["absolute_delta_bound"]=float(.5*(c[y].mean()+c[~y].mean()))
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

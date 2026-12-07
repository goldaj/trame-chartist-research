"""ISOBARS: four equal-volume segments in a completed day."""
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

PROTOCOL="4455f76aeaa0f2d5d129d6b4a66f5d74ff2dc4a2"
CONTROLS=("additive","uniform","rotate")



def glyph(r,v,kind):
    if kind=="rotate": v=np.roll(v,5,axis=1)
    if kind=="uniform": v=np.ones_like(v)
    w=v+v.mean(1,keepdims=True)*.001
    w=np.where(w.sum(1,keepdims=True)>0,w,1.)
    w=w/w.sum(1,keepdims=True)
    b=np.c_[np.zeros(len(w)),np.cumsum(w,axis=1)]
    grid=np.arange(5)/4
    o=np.maximum(0.,np.minimum(b[:,1:,None],grid[None,None,1:])-np.maximum(b[:,:-1,None],grid[None,None,:-1]))
    f=o/w[:,:,None]
    np.testing.assert_allclose(f.sum(2),np.ones_like(w),atol=1e-10)
    norm=np.abs(r).sum(1,keepdims=True)
    p=np.divide(r,norm,out=np.zeros_like(r),where=norm>0)
    return np.round(np.c_[np.einsum("ni,nij->nj",p,f),np.einsum("ni,nij->nj",np.abs(p),f)],10)


def arms(t,paths,ix,volume):
    assert np.all(t[ix[:,None]+np.arange(-1,1)]==t[ix,None]+np.arange(-1,1)*DAY)
    q=np.c_[paths[ix-1,-1],paths[ix]]
    r=np.round(np.log(q[:,1:]/q[:,:-1]),12)
    w=volume[ix]
    assert np.isfinite(w).all() and w.min()>=0
    return {k:glyph(r,w,k) for k in ("isobars","uniform","rotate")}


def check():
    base_twin.check()
    r=np.ones((1,24))
    w=np.zeros_like(r);w[0,0]=1
    a=glyph(r,w,"isobars")
    assert a[0,0]<.02
    assert not np.array_equal(a,glyph(r,w,"rotate"))
    np.testing.assert_array_equal(glyph(r,w,"uniform"),np.full((1,8),.25))
    np.testing.assert_array_equal(glyph(r,0*w,"isobars"),np.full((1,8),.25))
    np.testing.assert_array_equal(a,glyph(r*7,w*11,"isobars"))
    assert not glyph(r*0,w,"isobars").any()
    rng=np.random.default_rng(42)
    p=np.exp(rng.normal(size=(11,24))*.02)
    v=rng.uniform(size=p.shape)
    t=np.arange(11)*DAY
    ix=np.array([9])
    g=arms(t,p,ix,v)
    p[10]*=30
    v[10]*=50
    for k,w in arms(t,p*7,ix,v*13).items(): np.testing.assert_array_equal(g[k],w)
    try: arms(t+np.r_[np.zeros(9,dtype=int),DAY,DAY],p,ix,v)
    except AssertionError: pass
    else: raise AssertionError("gap accepted")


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
        out["paired_month"]={k:dict(ci95=np.quantile(boot["isobars"]-boot[k],[.025,.975]).tolist(),
                                    lower_corrected=float(np.quantile(boot["isobars"]-boot[k],.05/3)))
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
    extension=arms(t,paths,ix,volume)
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
    wins={k:sum(f["scores"]["isobars"]["ba"]>f["scores"][k]["ba"] for f in folds.values())
          for k in CONTROLS}
    c=(pp["isobars"]>p0)!=(pp["additive"]>p0)
    joined["absolute_delta_bound"]=float(.5*(c[y].mean()+c[~y].mean()))
    joined["years_positive"]=wins
    joined["passes"]=bool(min(wins.values())>=4 and all(v["lower_corrected"]>0 for v in joined["paired_month"].values()))
    proof={"t":when,"y":y,"prior":p0,**pp}
    h=sha256()
    for k,v in proof.items():
        h.update(k.encode());h.update(v.tobytes())
    metrics=dict(protocol=PROTOCOL,source_sha256=SOURCE,numpy=np.__version__,added_fields=8,folds=folds,pooled=joined,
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

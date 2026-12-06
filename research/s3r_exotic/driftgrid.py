"""DRIFTGRID: causal least-squares drift and endpoint residual."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.s3r_exotic.dr8 import H1,SOURCE,read,files,cohort,month,confusion,ba
from research.s3r_exotic.orbit import fields,ridge
from research.s3r_exotic.tide import clock

from research.s3r_exotic.rift import join,validate_minute_sources,check as check_rift

from research.s3r_exotic.pivot import describe as pivot_describe

from research.s3r_exotic.cushion import describe,check as check_cushion
from research.s3r_exotic.ember import compact

PROTOCOL="5300fcb76457b931148cbb3f1b0b63a2546bf711"
BASE=("cut","endpoint","perm")


def summaries(r):
    path=np.column_stack([np.zeros(len(r)),np.cumsum(r,axis=1)])
    n=r.shape[1]
    h=np.arange(n+1)-n/2
    slope=path@h/np.dot(h,h)
    mu=path.mean(1)
    total=np.abs(r).sum(1)
    norm=lambda z:np.divide(z,total,out=np.zeros(len(r)),where=total>0.)
    return (np.c_[norm(slope*n),norm(path[:,-1]-mu-slope*h[-1])],
            np.c_[norm(path[:,-1]),norm(path[:,-1]-mu)])


def refs(ts,p,j):
    rng=np.random.default_rng(20261206)
    ordered,endpoint,perm=[],[],[]
    valid=np.ones(len(j),dtype=bool)
    for n in (4,24,120):
        want=ts[j,None]+H1*np.arange(-n,1)
        ix=np.minimum(np.searchsorted(ts,want),len(ts)-1)
        w=p[ix]
        ok=(ts[ix]==want).all(1)&(np.isfinite(w)&(w>0)).all(1)
        valid&=ok
        r=np.diff(np.log(np.where(ok[:,None],w,1.)),axis=1)
        pi=np.r_[0,rng.permutation(np.arange(1,n-1)),n-1]
        np.testing.assert_allclose(r.sum(1),r[:,pi].sum(1),rtol=0.,atol=2e-14)
        a,b=summaries(r)
        ordered.append(a)
        endpoint.append(b)
        perm.append(summaries(r[:,pi])[0])
    arms={"driftgrid":ordered,"endpoint":endpoint,"perm":perm,"small":ordered[1:2]}
    return {k:np.c_[np.where(valid[:,None],np.concatenate(x,axis=1),0.),valid] for k,x in arms.items()}


def check():
    a,b=summaries(np.array([[1.,1.,1.,1.],[0,0,0,0]]))
    np.testing.assert_array_equal(a,[[1.,0.],[0.,0.]])
    np.testing.assert_array_equal(b,[[1.,.5],[0.,0.]])
    t=np.arange(128)*H1
    p=np.exp(np.cumsum(np.sin(np.arange(len(t))*.22)*.01))*100
    j=np.array([125])
    result=refs(t,p,j)
    p[126:]*=41.
    for k,out in refs(t,p*7,j).items():
        np.testing.assert_allclose(out,result[k],atol=1e-12)
    keep=np.arange(len(t))!=16
    assert all(not x.any() for x in refs(t[keep],p[keep],j-1).values())


def summary(t,y,prior,pred):
    months,g=np.unique(month(t),return_inverse=True)
    draws=np.random.default_rng(20261206).integers(len(months),size=(2000,len(months)))
    score={}
    boot={}
    for k,p in pred.items():
        c=confusion(y,p,prior)
        blocks=np.array([c[g==i].sum(axis=0) for i in range(len(months))])
        boot[k]=ba(blocks[draws].sum(axis=1))
        score[k]=dict(ba=float(ba(c.sum(axis=0))),brier=float(np.mean((p-y)**2)),
                      ci95=np.quantile(boot[k],[.025,.975]).tolist())
    comparisons=[("driftgrid",b) for b in (*BASE,"hour","whole","small")]
    delta={a+"_vs_"+b:np.quantile(boot[a]-boot[b],[.025,.975]).tolist() for a,b in comparisons}
    corrected={a+"_vs_"+b:float(np.quantile(boot[a]-boot[b],.05/len(BASE))) for a,b in comparisons if b in BASE}
    return dict(scores=score,attribution_delta_ci95=delta,lower_corrected=corrected,n=len(y),months=len(months))



def run(folder,out,manifest):
    check()
    assert sha256(files(folder,"H1")[0].read_bytes()).hexdigest()==SOURCE
    minute_hashes=validate_minute_sources(folder,manifest)
    ts,price,vol=read("H1",folder)
    mt,mp,mv=read("M1",folder)
    j,k,has=cohort(ts,price,vol)
    t=ts[j[has]]+2*H1
    x=1e4*np.diff(np.log(price[j[has,None]+np.arange(-20,1)]),axis=1)
    y=price[k[has]]>price[j[has]]
    assert len(y)==78299
    o=fields(x,4)
    hour=np.c_[o,clock(t-H1)[:,:4]]
    pv,usable=pivot_describe(ts[j[has]],price[j[has]],mt,mp)
    features,mask=describe(ts[j[has]],price[j[has]],mt,mp)
    np.testing.assert_array_equal(mask,usable)
    base=np.c_[hour,pv["whole"]]
    cc=compact(features["cushion"])["post"]
    zs=refs(ts,price,j[has])
    root=np.c_[base,cc]
    inputs={"hour":hour,"whole":base,"cut":root,
            **{name:np.c_[root,v] for name,v in zs.items()}}
    all_preds={k:[] for k in ("constant",*inputs)}
    all_t,all_y,all_prior=[],[],[]
    folds={}
    for year in range(2017,2022):
        a,b=[int(np.datetime64(str(v),"s").astype(int)) for v in (year,year+1)]
        train=t<a-20*H1
        score=(t>=a)&(t<b)
        assert not (train&score).any() and t[train].max()+20*H1<t[score].min()
        prior=float(y[train].mean())
        pp={"constant":np.full(score.sum(),prior)}
        for name,f in inputs.items():
            pp[name]=ridge(f[train],f[score],y[train])
        folds[str(year)]=summary(t[score],y[score],prior,pp)
        folds[str(year)].update(train_n=int(train.sum()),joined=int(usable[score].sum()),last_training_label=int(t[train].max()),prior=prior,valid=int(zs["driftgrid"][score,-1].sum()))
        for k,p in pp.items():
            all_preds[k].append(p)
        all_t.append(t[score]);all_y.append(y[score]);all_prior.append(np.full(score.sum(),prior))
    t,y,pri=map(np.concatenate,(all_t,all_y,all_prior))
    assert np.all(t[:-1]<t[1:])
    pp={k:np.concatenate(p) for k,p in all_preds.items()}
    pooled=summary(t,y,pri,pp)
    years={name:int(sum(f["scores"]["driftgrid"]["ba"]>f["scores"][name]["ba"]
                       for f in folds.values())) for name in BASE}
    pooled["diagnostic"]=dict(years_positive=years,passes=bool(
        all(pooled["lower_corrected"]["driftgrid_vs_"+name]>0 for name in BASE)
        and min(years.values())>=4))
    proof=dict(t=t,y=y,prior=pri,**pp)
    h=sha256()
    for k,v in proof.items():
        h.update(k.encode())
        h.update(v.tobytes())
    manifest=dict(minute_hashes=minute_hashes,folds=folds,pooled=pooled,protocol=PROTOCOL,source_sha256=SOURCE,
                  implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),predictions_content_sha256=h.hexdigest(),
                  numpy=np.__version__)
    out.mkdir(parents=True,exist_ok=True)
    np.savez_compressed(out/"private_predictions.npz",**proof)
    (out/"metrics.json").write_text(json.dumps(manifest,indent=2,sort_keys=True)+"\n")
    for name,f in list(folds.items())+[("pooled",pooled)]:
        print(name,f["n"],{k:round(s["ba"]*100,4) for k,s in f["scores"].items()},f.get("diagnostic",{}))


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--data",type=Path,default=Path("input"))
    p.add_argument("--out",type=Path,required=True)
    p.add_argument("--manifest",type=Path,default=Path("research/data/reference/bitstamp_source_manifest.json"))
    args=p.parse_args()
    run(args.data,args.out,args.manifest)

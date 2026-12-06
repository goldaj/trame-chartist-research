"""TERMINALVOL: does the last price depend on the intensity of trading?"""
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

PROTOCOL="29ed8a5a11fac4c4b65bc5b4b85091d86df3deed"
BASE=("cut","unsigned","shift")


def diff(a,b):
    return np.divide(a-b,a+b,out=np.zeros(len(a)),where=a+b>0)


def refs(ts,close,mt,mp,mv):
    times=ts[:,None]+60*np.arange(60)
    pos=np.minimum(np.searchsorted(mt,times),len(mt)-1)
    c=mp[pos]
    q=mv[pos[:,-10:]]
    ok=np.all(mt[pos]==times,axis=1)&(np.isfinite(c)&(c>0.)).all(1)&(np.abs(1e4*np.log(c[:,-1]/close))<=1.)
    ok&=(np.isfinite(q)&(q>=0.)).all(1)
    v=np.where(ok[:,None],q,0.)
    a=np.c_[diff(v[:,-1],np.median(v[:,-5:-1],axis=1)),diff(v[:,-5:].sum(1),v[:,:5].sum(1))]
    actual=np.sign(np.c_[c[:,-1]-c[:,-2],c[:,-1]-c[:,-6]])
    early=np.sign(np.c_[c[:,-6]-c[:,-7],c[:,-6]-c[:,-11]])
    arms={"terminalvol":np.c_[a,a*actual],"unsigned":a,"shift":np.c_[a,a*early],"small":a*actual}
    return {k:np.c_[np.where(ok[:,None],v,0.),ok] for k,v in arms.items()}


def check():
    check_cushion()
    mt=np.arange(61)*60
    p=np.full(61,100.)
    v=np.ones(61)
    a=refs(np.array([0]),p[[59]],mt,p,v)
    assert all(not x[0,:-1].any() and x[0,-1]==1 for x in a.values())
    p[59]*=1.05
    v[59]*=5.
    a=refs(np.array([0]),p[[59]],mt,p,v)
    assert (a["small"][0,:-1]>0.).all() and not a["shift"][0,2:4].any()
    z=p*23.;z[-1]*=50
    for k,b in refs(np.array([0]),z[[59]],mt,z,v*7).items():
        np.testing.assert_allclose(a[k],b,atol=1e-12)
    keep=np.arange(61)!=13
    assert all(not x.any() for x in refs(np.array([0]),p[[59]],mt[keep],p[keep],v[keep]).values())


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
    comparisons=[("terminalvol",b) for b in (*BASE,"hour","whole","small")]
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
    zs=refs(ts[j[has]],price[j[has]],mt,mp,mv)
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
        folds[str(year)].update(train_n=int(train.sum()),joined=int(usable[score].sum()),last_training_label=int(t[train].max()),prior=prior,valid=int(zs["terminalvol"][score,-1].sum()))
        for k,p in pp.items():
            all_preds[k].append(p)
        all_t.append(t[score]);all_y.append(y[score]);all_prior.append(np.full(score.sum(),prior))
    t,y,pri=map(np.concatenate,(all_t,all_y,all_prior))
    assert np.all(t[:-1]<t[1:])
    pp={k:np.concatenate(p) for k,p in all_preds.items()}
    pooled=summary(t,y,pri,pp)
    years={name:int(sum(f["scores"]["terminalvol"]["ba"]>f["scores"][name]["ba"]
                       for f in folds.values())) for name in BASE}
    pooled["diagnostic"]=dict(years_positive=years,passes=bool(
        all(pooled["lower_corrected"]["terminalvol_vs_"+name]>0 for name in BASE)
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

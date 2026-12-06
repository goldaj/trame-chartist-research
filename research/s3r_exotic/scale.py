"""SCALE: train-only balancing of three existing grammar blocks."""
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

from research.s3r_exotic import wake,cancel,cairn

PROTOCOL="b858dce16cf0d7141182ff617c1a67217952004b"
FAMILIES=("wake","cancel","cairn")
CONTROLS={"wake":"shuffle","cancel":"rotation","cairn":"uniform"}
COLUMNS={"wake":np.array([0]),"cancel":np.arange(4,14),"cairn":np.arange(4,12)}
MASK={"wake":np.array([1]),"cancel":np.full(10,3),"cairn":np.repeat([1,3],4)}
BASE=("cut","original","control","noise")


def scales(x):
    return 1./np.maximum(.01,x.std(0))


def scaled(x,z,ix):
    w=scales(x[:,ix])
    a,b=x.copy(),z.copy()
    a[:,ix]*=w
    b[:,ix]*=w
    return a,b,w


def check():
    wake.check(); cancel.check(); cairn.check()
    y=np.tile([0,1],500).astype(bool)
    useful=(2*y.astype(float)-1)*.001
    nuisance=2*y.astype(float)-1
    nuisance[:490]*=-1
    a=np.c_[nuisance,useful]
    b=np.roll(a,11,axis=0)
    yb=np.roll(y,11)
    u,v,w=scaled(a,b,np.array([1]))
    raw=float(ba(confusion(yb,ridge(a,b,y),.5).sum(0)))
    fixed=float(ba(confusion(yb,ridge(u,v,y),.5).sum(0)))
    assert fixed-raw>=.1
    b*=3000
    q,z,p=scaled(a,b,np.array([1]))
    np.testing.assert_array_equal(q,u)
    np.testing.assert_array_equal(p,w)
    assert w[0]==100.
    return dict(raw_ba=raw,balanced_ba=fixed)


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
    pairs=[(f+"_scaled",c if c=="cut" else f+"_"+c) for f in FAMILIES for c in BASE]
    delta={a+"_vs_"+b:np.quantile(boot[a]-boot[b],[.025,.975]).tolist() for a,b in pairs}
    corrected={a+"_vs_"+b:float(np.quantile(boot[a]-boot[b],.05/len(pairs))) for a,b in pairs}
    return dict(scores=score,attribution_delta_ci95=delta,lower_corrected=corrected,n=len(y),months=len(months))


def run(folder,out,manifest):
    fixture=check()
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
    ix=j[has]
    candidates={"wake":wake.references(ts,price,ix,mt,mp,mv),
                "cancel":cancel.references(ts,price,ix,mt,mp),
                "cairn":cairn.references(ts,price,vol,ix)}
    root=np.c_[base,cc]
    noise={}
    for seed,f in enumerate(FAMILIES,20261206):
        data=candidates[f][f]
        fake=np.random.default_rng(seed).normal(size=(len(t),len(COLUMNS[f])))
        noise[f]=data.copy()
        noise[f][:,COLUMNS[f]]=np.where(data[:,MASK[f]]>0,fake,0.)
    all_preds={k:[] for k in ("constant","hour","whole","cut",*(f+"_"+c for f in FAMILIES for c in ("original","scaled","control","noise")))}
    all_t,all_y,all_prior=[],[],[]
    folds={}
    for year in range(2017,2022):
        a,b=[int(np.datetime64(str(v),"s").astype(int)) for v in (year,year+1)]
        train=t<a-20*H1
        score=(t>=a)&(t<b)
        assert not (train&score).any() and t[train].max()+20*H1<t[score].min()
        prior=float(y[train].mean())
        pp={"constant":np.full(score.sum(),prior)}
        for name,data in {"hour":hour,"whole":base,"cut":root}.items():
            pp[name]=ridge(data[train],data[score],y[train])
        gain_factors={}
        for f in FAMILIES:
            raw=candidates[f][f]
            pp[f+"_original"]=ridge(np.c_[root[train],raw[train]],np.c_[root[score],raw[score]],y[train])
            gain_factors[f]={}
            for name,data in (("scaled",raw),("control",candidates[f][CONTROLS[f]]),("noise",noise[f])):
                u,v,w=scaled(data[train],data[score],COLUMNS[f])
                pp[f+"_"+name]=ridge(np.c_[root[train],u],np.c_[root[score],v],y[train])
                gain_factors[f][name]=w.tolist()
        folds[str(year)]=summary(t[score],y[score],prior,pp)
        folds[str(year)].update(train_n=int(train.sum()),joined=int(usable[score].sum()),
                               last_training_label=int(t[train].max()),prior=prior,factors=gain_factors)
        for k,p in pp.items():
            all_preds[k].append(p)
        all_t.append(t[score]);all_y.append(y[score]);all_prior.append(np.full(score.sum(),prior))
    t,y,pri=map(np.concatenate,(all_t,all_y,all_prior))
    assert np.all(t[:-1]<t[1:])
    pp={k:np.concatenate(p) for k,p in all_preds.items()}
    pooled=summary(t,y,pri,pp)
    for f in FAMILIES:
        comparisons={c:c if c=="cut" else f+"_"+c for c in BASE}
        years={c:int(sum(fold["scores"][f+"_scaled"]["ba"]>fold["scores"][name]["ba"]
                         for fold in folds.values())) for c,name in comparisons.items()}
        pooled.setdefault("diagnostic",{})[f]=dict(years_positive=years,passes=bool(
            all(pooled["lower_corrected"][f+"_scaled_vs_"+name]>0 for name in comparisons.values())
            and min(years.values())>=4))
    proof=dict(t=t,y=y,prior=pri,**pp)
    h=sha256()
    for k,v in proof.items():
        h.update(k.encode())
        h.update(v.tobytes())
    manifest=dict(minute_hashes=minute_hashes,folds=folds,pooled=pooled,protocol=PROTOCOL,source_sha256=SOURCE,
                  implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),predictions_content_sha256=h.hexdigest(),
                  numpy=np.__version__,fixture=fixture)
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

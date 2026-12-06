"""BIFURCATE: mixture of small- and large-motion directional forecasts."""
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



PROTOCOL="dc5508b23e6cebce543407fbd6645470cf81dae6"
BASE=("cut","fixed_size","shuffled_size")


def mix(p,small,big):
    q=np.clip(p,0.,1.)
    return (1.-q)*np.clip(small,0.,1.)+q*np.clip(big,0.,1.)


def factor(x,y,m,train,score):
    cut=float(np.median(m[train]))
    large=m>cut
    low=train&~large
    high=train&large
    assert low.any() and high.any()
    a=ridge(x[low],x[score],y[low])
    b=ridge(x[high],x[score],y[high])
    gate=ridge(x[train],x[score],large[train])
    perm=np.random.default_rng(20261206).permutation(large[train])
    assert perm.sum()==large[train].sum()
    shuffled=ridge(x[train],x[score],perm)
    return {"bifurcate":mix(gate,a,b),"fixed_size":mix(large[train].mean(),a,b),
            "shuffled_size":mix(shuffled,a,b)}


def check():
    check_cushion()
    np.testing.assert_array_equal(mix([0.,.5,1.],[.25,.25,0.],[1.,.75,.125]),[.25,.5,.125])
    np.testing.assert_array_equal(mix([-1.,2.,.4],[2.,-1.,0.],[0.,2.,1.]),[1.,1.,.4])
    x=np.arange(12,dtype=float)[:,None]
    m=np.arange(12,dtype=float)/10
    y=(np.arange(12)%3==0)
    train=np.arange(12)<8
    score=~train
    a=factor(x,y,m,train,score)
    changed=y.copy();changed[score]=False
    future=m.copy();future[score]=9e10
    b=factor(x,changed,future,train,score)
    for k in a:
        np.testing.assert_array_equal(a[k],b[k])
        assert len(a[k])==4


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
    comparisons=[("bifurcate",b) for b in (*BASE,"hour","whole")]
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
    size=np.abs(np.log(price[k[has]]/price[j[has]]))
    root=np.c_[base,cc]
    all_preds={k:[] for k in ("constant","hour","whole","cut","bifurcate","fixed_size","shuffled_size")}
    all_t,all_y,all_prior=[],[],[]
    folds={}
    for year in range(2017,2022):
        a,b=[int(np.datetime64(str(v),"s").astype(int)) for v in (year,year+1)]
        train=t<a-20*H1
        score=(t>=a)&(t<b)
        assert not (train&score).any() and t[train].max()+20*H1<t[score].min()
        prior=float(y[train].mean())
        pp={"constant":np.full(score.sum(),prior)}
        for name,f in {"hour":hour,"whole":base,"cut":root}.items():
            pp[name]=ridge(f[train],f[score],y[train])
        split=float(np.median(size[train]))
        pp.update(factor(root,y,size,train,score))
        folds[str(year)]=summary(t[score],y[score],prior,pp)
        folds[str(year)].update(train_n=int(train.sum()),joined=int(usable[score].sum()),last_training_label=int(t[train].max()),prior=prior,train_large=int((size[train]>split).sum()),score_large=int((size[score]>split).sum()),threshold_log=split)
        for k,p in pp.items():
            all_preds[k].append(p)
        all_t.append(t[score]);all_y.append(y[score]);all_prior.append(np.full(score.sum(),prior))
    t,y,pri=map(np.concatenate,(all_t,all_y,all_prior))
    assert np.all(t[:-1]<t[1:])
    pp={k:np.concatenate(p) for k,p in all_preds.items()}
    pooled=summary(t,y,pri,pp)
    years={name:int(sum(f["scores"]["bifurcate"]["ba"]>f["scores"][name]["ba"]
                       for f in folds.values())) for name in BASE}
    pooled["diagnostic"]=dict(years_positive=years,passes=bool(
        all(pooled["lower_corrected"]["bifurcate_vs_"+name]>0 for name in BASE)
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

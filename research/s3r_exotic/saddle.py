"""SADDLE: overlap of the current H1 candle with preceding high-low ranges."""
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
from research.s3r_exotic.terrace import ranges

PROTOCOL="5292c3cf13a0cd6d9f14b7a40411edf069f10270"
BASE=("cut","center","mirror")


def intervals(l,h,a,b):
    width=h-l
    ov=np.maximum(0.,np.minimum(h,b)-np.maximum(l,a))
    union=width+b-a-ov
    j=np.divide(ov,union,out=(l==a).astype(float),where=union>0)
    upper=np.maximum(0.,h-np.maximum(l,b))
    lower=np.maximum(0.,np.minimum(h,a)-l)
    pt=(l>b).astype(float)-(l<a)
    excess=np.divide(upper-lower,width,out=pt,where=width>0)
    return np.c_[j,excess]


def references(ts,p,lo,hi,i):
    lags=np.arange(12,-1,-1)
    expected=ts[i,None]-H1*lags
    j=np.minimum(np.searchsorted(ts,expected),len(ts)-1)
    ok=(ts[j]==expected).all(axis=1)
    c=p[j];a=lo[j];b=hi[j]
    ok&=(np.isfinite(c)&np.isfinite(a)&np.isfinite(b)&(a>0)&(a<=c)&(c<=b)).all(1)
    c,a,b=[np.log(np.where(ok[:,None],v,1.)) for v in (c,a,b)]
    cent=c[:,-1:]
    c,a,b=(c-cent,a-cent,b-cent)
    def feat(a,b,l=None,h=None):
        low=a[:,-1] if l is None else l
        high=b[:,-1] if h is None else h
        return np.column_stack([intervals(low,high,a[:,-w-1:-1].min(1),b[:,-w-1:-1].max(1)) for w in (1,4,12)])
    span=(b-a)/2.
    main=feat(a,b)
    arms={"saddle":main[:,:4],"center":feat(c-span,c+span)[:,:4],
          "mirror":feat(a,b,-b[:,-1],-a[:,-1])[:,:4],"small":main[:,:2],"rich":main}
    return {k:np.c_[np.where(ok[:,None],v,0.),ok] for k,v in arms.items()}


def check():
    check_cushion()
    a,b,c,d=map(np.array,([0.,2.,1.],[2.,2.,1.],[1.,0.,1.],[3.,1.,1.]))
    np.testing.assert_allclose(intervals(a,b,c,d),[[1/3.,-.5],[0.,1.],[1.,0.]])
    ts=np.arange(16)*H1
    p=100+np.sin(np.arange(16)*.51)
    low=p-.5
    high=p+.8
    a=references(ts,p,low,high,np.array([13]))
    for k,b in references(ts,p*41,low*41,high*41,np.array([13])).items():
        np.testing.assert_allclose(a[k],b,atol=1e-12)
    high[14:]*=50
    for k,b in references(ts,p,low,high,np.array([13])).items():
        np.testing.assert_array_equal(a[k],b)
    keep=np.arange(16)!=5
    assert all(not x.any() for x in references(ts[keep],p[keep],low[keep],high[keep],np.array([12])).values())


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
    comparisons=[("saddle",b) for b in (*BASE,"hour","whole","small","rich")]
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
    lo,hi=ranges(folder,ts)
    zs=references(ts,price,lo,hi,j[has])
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
        folds[str(year)].update(train_n=int(train.sum()),joined=int(usable[score].sum()),last_training_label=int(t[train].max()),prior=prior,valid=int(zs["saddle"][score,-1].sum()))
        for k,p in pp.items():
            all_preds[k].append(p)
        all_t.append(t[score]);all_y.append(y[score]);all_prior.append(np.full(score.sum(),prior))
    t,y,pri=map(np.concatenate,(all_t,all_y,all_prior))
    assert np.all(t[:-1]<t[1:])
    pp={k:np.concatenate(p) for k,p in all_preds.items()}
    pooled=summary(t,y,pri,pp)
    years={name:int(sum(f["scores"]["saddle"]["ba"]>f["scores"][name]["ba"]
                       for f in folds.values())) for name in BASE}
    pooled["diagnostic"]=dict(years_positive=years,passes=bool(
        all(pooled["lower_corrected"]["saddle_vs_"+name]>0 for name in BASE)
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

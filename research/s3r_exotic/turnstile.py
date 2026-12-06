"""TURNSTILE: weekly-relative hourly volume surprise."""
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

PROTOCOL="c2456f0c39876ca2a4ed48a9dcd322b76620f2b5"
BASE=("cut","offset","daily")


LAGS={"turnstile":168*np.arange(1,5),"offset":168*np.arange(1,5)+6,"daily":24*np.arange(1,5)}


def lookup(ts,i,lags):
    expected=ts[i,None]-H1*lags
    j=np.minimum(np.searchsorted(ts,expected),len(ts)-1)
    return j,(ts[j]==expected).all(axis=1)


def field(current,old,sign,ok):
    rank=np.sign(current[:,None]-old).mean(1)
    median=np.median(old,axis=1)
    den=current+median
    ratio=np.divide(current-median,den,out=np.zeros(len(den)),where=den>0)
    return np.where(ok[:,None],np.c_[rank,ratio,rank*sign,ratio*sign],0.)


def references(ts,p,v,i):
    ix={}
    prev,c=lookup(ts,i,np.array([1]))
    ok=c&np.isfinite(v[i])&(v[i]>=0)
    for k,l in LAGS.items():
        j,c=lookup(ts,i,l)
        ix[k]=j
        ok&=c&(np.isfinite(v[j])&(v[j]>=0)).all(axis=1)
    sign=np.sign(p[i]-p[prev[:,0]])
    a={k:field(v[i],v[j],sign,ok) for k,j in ix.items()}
    nq=p*v
    a["small"]=a["turnstile"][:,:1]
    a["rich"]=np.c_[a["turnstile"],field(nq[i],nq[ix["turnstile"]],sign,ok)]
    return {k:np.c_[q,ok] for k,q in a.items()}


def check():
    check_cushion()
    j=700
    t=np.arange(701)*H1
    p=np.arange(701,dtype=float)+10
    v=np.ones(701)
    a=references(t,p,v,np.array([j]))
    np.testing.assert_array_equal(a["turnstile"],[[0.,0.,0.,0.,1.]])
    v[j]=3
    a=references(t,p,v,np.array([j]))
    np.testing.assert_array_equal(a["turnstile"],[[1.,.5,1.,.5,1.]])
    z=references(t,p*7,v*15,np.array([j]))
    for k in a:
        np.testing.assert_allclose(a[k],z[k],atol=1e-14)
    b=references(np.r_[t,t[-1]+H1],np.r_[p,.1],np.r_[v,89.],np.array([j]))
    for k in a:
        np.testing.assert_array_equal(a[k],b[k])
    keep=t!=t[j-168]
    b=references(t[keep],p[keep],v[keep],np.array([j-1]))
    assert all(not x.any() for x in b.values())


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
    comparisons=[("turnstile",b) for b in (*BASE,"hour","whole","small","rich")]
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
    zs=references(ts,price,vol,j[has])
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
        folds[str(year)].update(train_n=int(train.sum()),joined=int(usable[score].sum()),last_training_label=int(t[train].max()),prior=prior,valid=int(zs["turnstile"][score,-1].sum()))
        for k,p in pp.items():
            all_preds[k].append(p)
        all_t.append(t[score]);all_y.append(y[score]);all_prior.append(np.full(score.sum(),prior))
    t,y,pri=map(np.concatenate,(all_t,all_y,all_prior))
    assert np.all(t[:-1]<t[1:])
    pp={k:np.concatenate(p) for k,p in all_preds.items()}
    pooled=summary(t,y,pri,pp)
    years={name:int(sum(f["scores"]["turnstile"]["ba"]>f["scores"][name]["ba"]
                       for f in folds.values())) for name in BASE}
    pooled["diagnostic"]=dict(years_positive=years,passes=bool(
        all(pooled["lower_corrected"]["turnstile_vs_"+name]>0 for name in BASE)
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

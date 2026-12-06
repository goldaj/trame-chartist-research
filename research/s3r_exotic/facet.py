"""FACET: fine-scale deviation from a projected coarse segment."""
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



PROTOCOL="d0b11606be753ab99a45d5eac37c642d38e9b163"
BASE=("cut","horizontal","delayed")
POINTS=np.array([14,29,44,59])
FRACTIONS=np.arange(1,5)*.25


def shape(path, anchor, slope, scale):
    q=np.clip((path-anchor[:,None]-FRACTIONS*slope[:,None])/scale[:,None],-8.,8.)
    return np.c_[q,(q>0.).mean(1),q[:,-1]-np.median(q,axis=1)]


def references(ts,close,i,mt,mp,mv):
    times=ts[i,None]+60*np.arange(60)
    pos=np.minimum(np.searchsorted(mt,times),len(mt)-1)
    p=mp[pos]
    mask=np.all(mt[pos]==times,axis=1)&(np.abs(1e4*np.log(p[:,-1]/close[i]))<=1.)
    h=np.log(close[i[:,None]+np.arange(-4,0)])
    slopes=np.diff(h,axis=1)
    scale=np.maximum(1e-8,np.abs(slopes).sum(1))
    path=np.log(p[:,POINTS])
    ans={}
    for name,q in (("facet",slopes[:,-1]),("horizontal",np.zeros(len(i))),("delayed",slopes[:,0])):
        f=shape(path,h[:,-1],q,scale)
        ans[name]=np.c_[np.where(mask[:,None],f,0.),mask]
    ans["small"]=ans["facet"][:,[3,6]]
    return ans


def check():
    check_cushion()
    anchor=np.array([4.])
    slope=np.array([.5])
    path=anchor[:,None]+FRACTIONS*slope[:,None]
    np.testing.assert_array_equal(shape(path,anchor,slope,np.ones(1)),0.)
    assert shape(path,anchor,-slope,np.ones(1))[0,4]==1
    mt=np.arange(301)*60
    ts=np.arange(5)*H1
    p=100+np.sin((np.arange(301)//3)*.3)
    v=3+np.cos(np.arange(301)*.7)
    h=p[np.arange(5)*60+59].copy()
    i=np.array([4])
    a=references(ts,h,i,mt,p,v)
    assert a["facet"][0,-1]==1 and not np.array_equal(a["facet"],a["delayed"])
    b=references(ts,h*3000,i,mt,p*3000,v*20)
    for k in a:
        np.testing.assert_allclose(a[k],b[k],atol=1e-10)
    p[-1]*=43; v[-1]*=5
    b=references(ts,h,i,mt,p,v)
    for k in a:
        np.testing.assert_array_equal(a[k],b[k])
    keep=np.arange(301)!=251
    b=references(ts,h,i,mt[keep],p[keep],v[keep])
    assert not any(v.any() for v in b.values())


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
    comparisons=[("facet",b) for b in (*BASE,"hour","whole","small")]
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
    root=np.c_[base,cc]
    zs=references(ts,price,j[has],mt,mp,mv)
    inputs={"hour":hour,"whole":base,"cut":root,**{name:np.c_[root,f] for name,f in zs.items()}}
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
        folds[str(year)].update(train_n=int(train.sum()),joined=int(usable[score].sum()),last_training_label=int(t[train].max()),prior=prior)
        for k,p in pp.items():
            all_preds[k].append(p)
        all_t.append(t[score]);all_y.append(y[score]);all_prior.append(np.full(score.sum(),prior))
    t,y,pri=map(np.concatenate,(all_t,all_y,all_prior))
    assert np.all(t[:-1]<t[1:])
    pp={k:np.concatenate(p) for k,p in all_preds.items()}
    pooled=summary(t,y,pri,pp)
    years={name:int(sum(f["scores"]["facet"]["ba"]>f["scores"][name]["ba"]
                       for f in folds.values())) for name in BASE}
    pooled["diagnostic"]=dict(years_positive=years,passes=bool(
        all(pooled["lower_corrected"]["facet_vs_"+name]>0 for name in BASE)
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

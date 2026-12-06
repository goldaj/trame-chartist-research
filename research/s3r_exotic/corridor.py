"""CORRIDOR: prequential minute projections and excursion syntax."""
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

PROTOCOL="e75df3159b3eefa5e71c22bdb9ff0eb5dd3d3725"
BASE=("cut","median","sequence")
PERM=np.r_[np.random.default_rng(20261206).permutation(31),31]
GRID=np.arange(12)-5.5


def residual(p, project=True):
    past=np.lib.stride_tricks.sliding_window_view(p[:,:-1],12,axis=1)[:,-32:]
    diff=np.diff(past,axis=2)
    width=np.maximum(2*np.median(np.abs(diff),axis=2),1e-8)
    if project:
        center=past.mean(2)+6.5*((past-past[:,:,:1])*GRID).sum(2)/(GRID@GRID)
    else:
        center=np.median(past,axis=2)
    return np.clip((p[:,-32:]-center)/width,-8.,8.)


def shape(z):
    outside=np.abs(z)>1
    age=np.min(np.where(outside,np.arange(31,-1,-1),32),axis=1)/32.
    return np.c_[z[:,-1],outside.mean(1),(outside[:,:-1]&~outside[:,1:]).mean(1),age]


def references(ts,close,i,mt,mp,mv):
    times=ts[i,None]+60*np.arange(60)
    pos=np.minimum(np.searchsorted(mt,times),len(mt)-1)
    p=mp[pos]
    mask=np.all(mt[pos]==times,axis=1)&(np.abs(1e4*np.log(p[:,-1]/close[i]))<=1.)
    a=np.log(p)
    z=residual(a)
    out={}
    for name,q in (("corridor",z),("median",residual(a,False)),("sequence",z[:,PERM])):
        f=shape(q)
        out[name]=np.c_[np.where(mask[:,None],f,0.),mask]
    out["small"]=out["corridor"][:,[0,4]]
    return out


def check():
    check_cushion()
    a=np.arange(60,dtype=float)[None,:]*.02
    np.testing.assert_allclose(residual(a),0,atol=1e-12)
    z=residual(a)
    q=a.copy()
    q[:,-4]+=.2
    v=residual(q)
    np.testing.assert_array_equal(v[:,:-4],z[:,:-4])
    assert abs(v[0,-4])>1
    np.testing.assert_allclose(shape(np.r_[np.zeros(30),2.,0.][None,:]),[[0,1/32,1/31,1/32]])
    mt=np.arange(61)*60; ts=np.array([0])
    p=100+np.sin(np.arange(61)*.3)
    v=3+np.cos(np.arange(61)*.7)
    a=references(ts,p[[59]],np.array([0]),mt,p,v)
    assert all(f[0,-1]==1 for f in a.values())
    b=references(ts,p[[59]]*3000,np.array([0]),mt,p*3000,v*20)
    for k in a:
        np.testing.assert_allclose(a[k],b[k],atol=1e-10)
    p[-1]*=43
    b=references(ts,p[[59]],np.array([0]),mt,p,v)
    for k in a:
        np.testing.assert_array_equal(a[k],b[k])
    keep=np.arange(61)!=13
    b=references(ts,p[[59]],np.array([0]),mt[keep],p[keep],v[keep])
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
    comparisons=[("corridor",b) for b in (*BASE,"hour","whole","small")]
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
    zs=references(ts,price,j[has],mt,mp,mv)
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
        folds[str(year)].update(train_n=int(train.sum()),joined=int(usable[score].sum()),last_training_label=int(t[train].max()),prior=prior,
                               corridor_joined=int(zs["corridor"][score,-1].sum()))
        for k,p in pp.items():
            all_preds[k].append(p)
        all_t.append(t[score]);all_y.append(y[score]);all_prior.append(np.full(score.sum(),prior))
    t,y,pri=map(np.concatenate,(all_t,all_y,all_prior))
    assert np.all(t[:-1]<t[1:])
    pp={k:np.concatenate(p) for k,p in all_preds.items()}
    pooled=summary(t,y,pri,pp)
    years={name:int(sum(f["scores"]["corridor"]["ba"]>f["scores"][name]["ba"]
                       for f in folds.values())) for name in BASE}
    pooled["diagnostic"]=dict(years_positive=years,passes=bool(
        all(pooled["lower_corrected"]["corridor_vs_"+name]>0 for name in BASE)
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

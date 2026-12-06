"""HINGE: split M1 close-to-close returns without changing their net path."""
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

from research.s3r_exotic.wick import read_ohlc

PROTOCOL="7ebdb7f90a8d6a5ddcc840874ca070bbb32602b0"
BASE=("cut","rotation","shuffled")
PERM=np.random.default_rng(20261206).permutation(59)


def components(c,o):
    r=np.log(c[:,1:]/c[:,:-1])
    g=np.log(o[:,1:]/c[:,:-1])
    return r,g


def encode(r,g):
    b=r-g
    s=np.abs(g).sum(1)+np.abs(b).sum(1)
    denom=np.where(s>0,s,1.)
    return np.c_[g.sum(1)/denom,np.abs(g).sum(1)/denom,
                 np.maximum(0.,s-np.abs(r).sum(1))/denom,np.sign(g*b).mean(1)]


def references(ts,close,i,mt,mohlc):
    times=ts[i,None]+60*np.arange(60)
    pos=np.minimum(np.searchsorted(mt,times),len(mt)-1)
    bars=mohlc[pos]
    o,h,l,c=bars.transpose(2,0,1)
    valid=np.isfinite(bars).all(2)&(l>0)&(l<=np.minimum(o,c))&(h>=np.maximum(o,c))
    o=np.where(valid,o,1.)
    c=np.where(valid,c,1.)
    mask=np.all(mt[pos]==times,axis=1)&valid.all(1)&(np.abs(1e4*np.log(c[:,-1]/close[i]))<=1.)
    r,g=components(c,o)
    out={}
    for name,q in (("hinge",g),("rotation",np.roll(g,7,axis=1)),("shuffled",g[:,PERM])):
        f=np.column_stack([encode(r[:,-w:],q[:,-w:]) for w in (10,20,59)])
        out[name]=np.c_[np.where(mask[:,None],f,0.),mask]
    out["small"]=out["hinge"][:,[0,1,12]]
    return out


def check():
    check_cushion()
    c=np.array([[100.,110.,100.]])
    a=np.array([[100.,100.,110.]])
    b=np.array([[100.,121.,121.]])
    ra,ga=components(c,a)
    rb,gb=components(c,b)
    np.testing.assert_array_equal(ra,rb)
    np.testing.assert_allclose(gb+np.log(c[:,1:]/b[:,1:]),rb,atol=1e-14)
    assert np.all(ga==0.) and np.any(encode(ra,ga)!=encode(rb,gb))
    mt=np.arange(61)*60; ts=np.array([0])
    c=100+np.sin(np.arange(61)*.3)
    o=c+np.cos(np.arange(61)*.4)/10
    p=np.c_[o,np.maximum(c,o)+.3,np.minimum(c,o)-.4,c]
    q=references(ts,c[[59]],np.array([0]),mt,p)
    assert all(f[0,-1]==1 for f in q.values())
    z=references(ts,c[[59]]*3000,np.array([0]),mt,p*3000)
    for k in q:
        np.testing.assert_allclose(q[k],z[k],atol=1e-12)
    p[-1]*=43
    z=references(ts,c[[59]],np.array([0]),mt,p)
    for k in q:
        np.testing.assert_array_equal(q[k],z[k])
    keep=np.arange(61)!=13
    z=references(ts,c[[59]],np.array([0]),mt[keep],p[keep])
    assert not any(v.any() for v in z.values())
    p[13,2]=p[13,1]+.3
    q=references(ts,c[[59]],np.array([0]),mt,p)
    assert not any(v.any() for v in q.values())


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
    comparisons=[("hinge",b) for b in (*BASE,"hour","whole","small")]
    delta={a+"_vs_"+b:np.quantile(boot[a]-boot[b],[.025,.975]).tolist() for a,b in comparisons}
    corrected={a+"_vs_"+b:float(np.quantile(boot[a]-boot[b],.05/len(BASE))) for a,b in comparisons if b in BASE}
    return dict(scores=score,attribution_delta_ci95=delta,lower_corrected=corrected,n=len(y),months=len(months))



def run(folder,out,manifest):
    check()
    assert sha256(files(folder,"H1")[0].read_bytes()).hexdigest()==SOURCE
    minute_hashes=validate_minute_sources(folder,manifest)
    ts,price,vol=read("H1",folder)
    mt,mohlc=read_ohlc(folder)
    mp=mohlc[:,3]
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
    zs=references(ts,price,j[has],mt,mohlc)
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
                               hinge_joined=int(zs["hinge"][score,-1].sum()))
        for k,p in pp.items():
            all_preds[k].append(p)
        all_t.append(t[score]);all_y.append(y[score]);all_prior.append(np.full(score.sum(),prior))
    t,y,pri=map(np.concatenate,(all_t,all_y,all_prior))
    assert np.all(t[:-1]<t[1:])
    pp={k:np.concatenate(p) for k,p in all_preds.items()}
    pooled=summary(t,y,pri,pp)
    years={name:int(sum(f["scores"]["hinge"]["ba"]>f["scores"][name]["ba"]
                       for f in folds.values())) for name in BASE}
    pooled["diagnostic"]=dict(years_positive=years,passes=bool(
        all(pooled["lower_corrected"]["hinge_vs_"+name]>0 for name in BASE)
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

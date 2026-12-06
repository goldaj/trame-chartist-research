"""THINWICK: conditional wick proportions in high and low volume minutes."""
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

from research.s3r_exotic.wick import read_ohlc,anatomy
from research.s3r_exotic.reckon import record

PROTOCOL="072f07f65149e2828480eba67829f546c08449f6"
BASE=("cut","unit","reverse")


def summarize(u,l,b,v):
    den=(v*(u+l+np.abs(b))).sum(1)
    return np.column_stack([np.divide((v*s).sum(1),den,out=np.zeros(len(v)),where=den>0.) for s in (l-u,l+u)])


def glyph(u,l,b,groups):
    return np.c_[summarize(u,l,b,groups),summarize(u,l,b,~groups)]


def refs(ts,close,mt,data,mv):
    times=ts[:,None]+60*np.arange(60)
    pos=np.minimum(np.searchsorted(mt,times),len(mt)-1)
    o,h,l,c=data[pos].transpose(2,0,1)
    w=mv[pos]
    good=(np.isfinite(data[pos]).all(2)&(l>0)&(h>=np.maximum(o,c))&(l<=np.minimum(o,c))&np.isfinite(w)&(w>=0.))
    cc=np.where(c>0.,c,1.)
    ok=np.all(mt[pos]==times,axis=1)&(np.abs(1e4*np.log(cc[:,-1]/close))<=1.)&good.all(1)
    u,d,b=anatomy(*(np.where(good,z,1.) for z in (o,h,l,c)))
    w=np.where(good,w,0.)
    hi=w>np.median(w,axis=1,keepdims=True)
    mid=np.broadcast_to(np.arange(60)>=30,hi.shape)
    arms={k:glyph(u,d,b,m) for k,m in (("thinwick",hi),("unit",mid),("reverse",hi[:,::-1]))}
    return {k:np.c_[np.where(ok[:,None],v,0.),ok] for k,v in arms.items()}


def check():
    r=np.array([[1.,0.]])
    l=np.array([[0.,2.]])
    b=np.array([[1.,0.]])
    np.testing.assert_allclose(summarize(r,l,b,np.array([[2.,1.]])),[[0.,2/3]])
    m=np.array([[True,False]])
    assert not np.array_equal(glyph(r,l,b,m),glyph(r,l,b,~m))
    mt=np.arange(62)*60
    c=np.linspace(101.,103.,62)
    q=np.c_[c,c*1.001,c*.998,c]
    w=np.arange(1.,63.)
    a=refs(np.array([0]),c[59:60],mt,q,w)
    assert a["thinwick"][0,-1]==1 and a["thinwick"][0,0]>0
    z=q*3.
    z[60:]*=41.
    for k,out in refs(np.array([0]),c[59:60]*3.,mt,z,w*20.).items():
        np.testing.assert_allclose(a[k],out,atol=1e-10)
    bad=q.copy()
    bad[58,1]=bad[58,0]*.99
    assert all(not x.any() for x in refs(np.array([0]),c[59:60],mt,bad,w).values())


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
    comparisons=[("thinwick",b) for b in (*BASE,"hour","whole")]
    delta={a+"_vs_"+b:np.quantile(boot[a]-boot[b],[.025,.975]).tolist() for a,b in comparisons}
    corrected={a+"_vs_"+b:float(np.quantile(boot[a]-boot[b],.05/len(BASE))) for a,b in comparisons if b in BASE}
    return dict(scores=score,attribution_delta_ci95=delta,lower_corrected=corrected,n=len(y),months=len(months))



def run(folder,out,manifest):
    check()
    assert sha256(files(folder,"H1")[0].read_bytes()).hexdigest()==SOURCE
    minute_hashes=validate_minute_sources(folder,manifest)
    ts,price,vol=read("H1",folder)
    mt,mp,mv=read("M1",folder)
    mt_ohlc,ohlc=read_ohlc(folder)
    np.testing.assert_array_equal(mt_ohlc,mt)
    np.testing.assert_array_equal(ohlc[:,3],mp)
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
    zs=refs(ts[j[has]],price[j[has]],mt,ohlc,mv)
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
        folds[str(year)].update(train_n=int(train.sum()),joined=int(usable[score].sum()),last_training_label=int(t[train].max()),prior=prior,valid=int(zs["thinwick"][score,-1].sum()))
        for k,p in pp.items():
            all_preds[k].append(p)
        all_t.append(t[score]);all_y.append(y[score]);all_prior.append(np.full(score.sum(),prior))
    t,y,pri=map(np.concatenate,(all_t,all_y,all_prior))
    assert np.all(t[:-1]<t[1:])
    pp={k:np.concatenate(p) for k,p in all_preds.items()}
    frozen,_=record(Path("."),54)
    for k,v in (("t",t),("y",y),("prior",pri),("cut",pp["cut"])):
        np.testing.assert_array_equal(v,frozen[k])
    pooled=summary(t,y,pri,pp)
    pooled["flips"]={k:int(np.count_nonzero((v>pri)!=(pp["cut"]>pri))) for k,v in pp.items()}
    pooled["eligible"]=sum(v["valid"] for v in folds.values())
    years={name:int(sum(f["scores"]["thinwick"]["ba"]>f["scores"][name]["ba"]
                       for f in folds.values())) for name in BASE}
    pooled["diagnostic"]=dict(years_positive=years,passes=bool(
        all(pooled["lower_corrected"]["thinwick_vs_"+name]>0 for name in BASE)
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

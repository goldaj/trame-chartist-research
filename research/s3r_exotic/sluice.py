"""SLUICE: ordinal first crossings of levels from the previous hour."""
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

PROTOCOL="c63b10f1bc3192499e5411101845b3d133622d11"
BASE=("cut","margins","canonical")


def minute(ts,close,mt,mp):
    times=ts[:,None]+60*np.arange(60)
    pos=np.minimum(np.searchsorted(mt,times),len(mt)-1)
    p=mp[pos]
    good=np.all(mt[pos]==times,axis=1)&(np.abs(1e4*np.log(p[:,-1]/close))<=1.)
    return p,good


def events(p,level):
    sides=(p[:,:,None]>=level[:,None,:]).astype(np.int8)
    d=np.diff(sides,axis=1)
    e=np.stack((d==1,d==-1),axis=-1).reshape(len(p),59,6)
    count=e.sum(1)
    present=count>0
    first=np.where(present,e.argmax(1),59)
    earlier=(first[:,None,:]<first[:,:,None]).sum(2)
    real=np.where(present,(1+earlier)/6.,0.)
    canonical=np.where(present,present.cumsum(1)/6.,0.)
    return count/59.,real,canonical


def references(ts,close,i,mt,mp):
    aa,ok=minute(ts[i],close[i],mt,mp)
    bb,prev=minute(ts[i]-H1,close[i-1],mt,mp)
    good=ok&prev&(ts[i]-ts[i-1]==H1)
    level=np.c_[bb[:,0],np.median(bb,axis=1),bb[:,-1]]
    count,real,canonical=events(aa,level)
    tv=np.maximum(0.25/1e4,np.abs(np.log(bb[:,1:]/bb[:,:-1])).sum(1))
    terminal=np.tanh(np.log(aa[:,-1:]/level)/tv[:,None])
    margin=np.c_[np.where(good[:,None],np.c_[count,terminal],0.),good]
    return {"margins":margin,"sluice":np.c_[margin,np.where(good[:,None],real,0.)],
            "canonical":np.c_[margin,np.where(good[:,None],canonical,0.)]}


def check():
    check_cushion()
    p=np.repeat(np.array([[100.,102.,100.,99.,100.]]),12,axis=1)
    q=np.repeat(np.array([[100.,99.,100.,102.,100.]]),12,axis=1)
    level=np.array([[99.5,100.5,101.5]])
    c,a,k=events(p,level)
    d,b,l=events(q,level)
    np.testing.assert_array_equal(c,d)
    np.testing.assert_array_equal(k,l)
    assert not np.array_equal(a,b)
    mt=np.arange(121)*60
    ts=np.arange(2)*H1
    mp=100+np.sin(np.arange(121)*.3)
    p=mp[[59,119]]
    q=references(ts,p,np.array([1]),mt,mp)
    assert q["margins"][0,9]==1
    for v in q.values():
        np.testing.assert_array_equal(v[:,:10],q["margins"])
    z=references(ts,p*3000,np.array([1]),mt,mp*3000)
    for k in q:
        np.testing.assert_allclose(q[k],z[k],atol=1e-12)
    mp[-1]*=43
    z=references(ts,p,np.array([1]),mt,mp)
    for k in q:
        np.testing.assert_array_equal(q[k],z[k])
    keep=np.arange(121)!=13
    z=references(ts,p,np.array([1]),mt[keep],mp[keep])
    assert not any(v.any() for v in z.values())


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
    comparisons=[("sluice",b) for b in (*BASE,"hour","whole")]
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
    zs=references(ts,price,j[has],mt,mp)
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
                               pair_joined=int(zs["margins"][score,9].sum()))
        for k,p in pp.items():
            all_preds[k].append(p)
        all_t.append(t[score]);all_y.append(y[score]);all_prior.append(np.full(score.sum(),prior))
    t,y,pri=map(np.concatenate,(all_t,all_y,all_prior))
    assert np.all(t[:-1]<t[1:])
    pp={k:np.concatenate(p) for k,p in all_preds.items()}
    pooled=summary(t,y,pri,pp)
    years={name:int(sum(f["scores"]["sluice"]["ba"]>f["scores"][name]["ba"]
                       for f in folds.values())) for name in BASE}
    pooled["diagnostic"]=dict(years_positive=years,passes=bool(
        all(pooled["lower_corrected"]["sluice_vs_"+name]>0 for name in BASE)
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

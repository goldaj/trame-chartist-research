"""KNOT: price and volume event boundary attribution"""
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

from research.s3r_exotic.cushion import describe as cushion_describe,check as check_cushion
from research.s3r_exotic.ember import compact

PROTOCOL="98e7fbd53e251e5ea0270ae3d66eeae2cf65ac7b"
BASE=("cut","volume","rolled")
NAMES=("cut","knot","volume","rolled")


def choose(r,v):
    a=np.abs(r[:,:-3])
    z=v[:,:-3]
    med=np.maximum(1e-12,np.median(z,axis=1))
    u=np.sqrt(np.clip(z/med[:,None],.25,4))
    return {k:a.shape[1]-1-np.argmax(q[:,::-1],axis=1) for k,q in
            zip(NAMES,(a,a*u,z,a*np.roll(u,a.shape[1]//2,axis=1)))}


def fields_for(r,j):
    n,w=r.shape
    age=w-1-j
    row=np.arange(n)
    v=r[row,j]
    ii=np.arange(w)[None,:]
    u=np.where(ii<age[:,None],r[row[:,None],np.minimum(w-1,j[:,None]+1+ii)],0.)
    d=np.maximum(.25,np.abs(r).sum(1))
    return np.where((v!=0)[:,None],np.c_[v/d,age/w,u.sum(1)/d],0.)


def describe(ts,close,mt,mp,mv):
    times=ts[:,None]+60*np.arange(60)
    pos=np.minimum(np.searchsorted(mt,times),len(mt)-1)
    mask=np.all(mt[pos]==times,axis=1)&(np.abs(1e4*np.log(mp[pos[:,-1]]/close))<=1.)
    cr=mp[pos]
    r=1e4*np.log(cr[:,1:]/cr[:,:-1])
    v=mv[pos[:,1:]]
    assert (v[mask]>=0).all()
    frames={k:[] for k in NAMES}
    indices={k:[] for k in NAMES}
    for w in (10,20,40):
        z=r[:,-w:]
        j=choose(z,v[:,-w:])
        for k in NAMES:
            indices[k].append(j[k])
            frames[k].append(fields_for(z,j[k]))
    return ({k:np.c_[np.where(mask[:,None],np.column_stack(q),0.),mask] for k,q in frames.items()},
            {k:np.column_stack(q) for k,q in indices.items()},mask)


def check():
    check_cushion()
    r=np.array([[4.,1.,3.,1.,1.,1.,1.,1.,0.,0.]])
    v=np.ones_like(r)
    j=choose(r,v)
    np.testing.assert_array_equal(j["cut"],j["knot"])
    v[0,2]=100.
    assert choose(r,v)["knot"][0]==2 and choose(r,20*v)["knot"][0]==2
    assert not fields_for(r*0,j["cut"]).any()
    t=np.arange(61)*60; p=100+np.random.default_rng(16).uniform(0,1,61)
    q=np.arange(61,dtype=float)+1.
    z,_,mask=describe(np.array([0]),p[59:60],t,p,q)
    z2,_,_=describe(np.array([0]),p[59:60]*3000,t,p*3000,q*20)
    for k in z:
        np.testing.assert_allclose(z[k],z2[k],atol=1e-10)
    p[-1]*=43;q[-1]*=22
    z2,_,_=describe(np.array([0]),p[59:60],t,p,q)
    for k in z:
        np.testing.assert_array_equal(z[k],z2[k])
    assert mask[0]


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
    comparisons=[("knot",b) for b in (*BASE,"hour","whole")]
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
    features,indices,mask=describe(ts[j[has]],price[j[has]],mt,mp,mv)
    check_full,_=cushion_describe(ts[j[has]],price[j[has]],mt,mp)
    np.testing.assert_array_equal(mask,usable)
    np.testing.assert_array_equal(features["cut"],compact(check_full["cushion"])["post"])
    base=np.c_[hour,pv["whole"]]
    inputs={"hour":hour,"whole":base,**{name:np.c_[base,v] for name,v in features.items()}}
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
                               event_change={name:(indices[name][score]!=indices["cut"][score]).mean(0).tolist()
                                             for name in NAMES})
        for k,p in pp.items():
            all_preds[k].append(p)
        all_t.append(t[score]);all_y.append(y[score]);all_prior.append(np.full(score.sum(),prior))
    t,y,pri=map(np.concatenate,(all_t,all_y,all_prior))
    assert np.all(t[:-1]<t[1:])
    pp={k:np.concatenate(p) for k,p in all_preds.items()}
    pooled=summary(t,y,pri,pp)
    years={name:int(sum(f["scores"]["knot"]["ba"]>f["scores"][name]["ba"]
                       for f in folds.values())) for name in BASE}
    pooled["diagnostic"]=dict(years_positive=years,passes=bool(
        all(pooled["lower_corrected"]["knot_vs_"+name]>0 for name in BASE)
        and years["cut"]>=4))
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

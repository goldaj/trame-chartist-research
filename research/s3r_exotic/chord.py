"""CHORD: terminal signed innovations relative to current hour net drift"""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.s3r_exotic.dr8 import H1,SOURCE,read,files,cohort,month,confusion,ba
from research.s3r_exotic.orbit import fields,ridge
from research.s3r_exotic.tide import clock

from research.s3r_exotic.rift import join,validate_minute_sources

PROTOCOL="e9aee59ff0ad3f208bd4ca8123a33b8078de1890"


def describe(r):
    residual,raw=[],[]
    net=r.sum(1)
    d=np.maximum(.25,np.abs(r).sum(1))
    for w in (5,10,20):
        old,new=r[:,-2*w:-w],r[:,-w:]
        a,b=np.abs(old).sum(1),np.abs(new).sum(1)
        s,t=old.sum(1),new.sum(1)
        first=a<=b
        s,t=np.where(first,s,t),np.where(first,t,s)
        a,b=np.minimum(a,b),np.maximum(a,b)
        v=(w/59.)*net
        raw.append(np.c_[s/d,t/d,a/d,b/d])
        residual.append(np.c_[(s-v)/d,(t-v)/d,a/d,b/d])
    return np.column_stack(residual),np.column_stack(raw),net[:,None]/d[:,None]


def chord(ts,price,mt,mp):
    times=ts[:,None]+60*np.arange(60)
    pos=np.minimum(np.searchsorted(mt,times),len(mt)-1)
    match=np.all(mt[pos]==times,axis=1)&(np.abs(1e4*np.log(mp[pos[:,-1]]/price))<=1.)
    c=mp[pos]
    r=1e4*np.log(c[:,1:]/c[:,:-1])
    return (*[np.where(match[:,None],v,0.) for v in describe(r)],match)


def check():
    p,_,_=describe(np.full((1,59),3.))
    cols=np.tile([0,1],3)+np.repeat([0,4,8],2)
    np.testing.assert_allclose(p[:,cols],0.,atol=1e-15)
    r=np.random.default_rng(20261206).normal(size=(12,59))
    for u,v in zip(describe(r),describe(-r)):
        sign=np.tile([-1,-1,1,1],3) if u.shape[1]==12 else -1
        np.testing.assert_array_equal(u*sign,v)
    t=np.arange(61)*60; p=100+np.random.default_rng(6).uniform(0,1,61)
    v=chord(np.array([0]),p[59:60],t,p)
    for u,w in zip(v,chord(np.array([0]),3000*p[59:60],t,3000*p)):
        np.testing.assert_allclose(u,w,atol=1e-11)
    p[-1]*=43
    for u,w in zip(v,chord(np.array([0]),p[59:60],t,p)):
        np.testing.assert_array_equal(u,w)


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
    comparisons=(("chord","hour"),("chord","raw"),("chord","sorted"),("chord","net"),("raw","hour"),("net","hour"))
    delta={a+"_vs_"+b:np.quantile(boot[a]-boot[b],[.025,.975]).tolist() for a,b in comparisons}
    return dict(scores=score,attribution_delta_ci95=delta,n=len(y),months=len(months))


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
    (r,_,s),complete,usable=join(ts[j[has]],price[j[has]],mt,mp,mv)
    residual,raw,net,mask=chord(ts[j[has]],price[j[has]],mt,mp)
    np.testing.assert_array_equal(mask,usable)
    inputs={"hour":hour,"sorted":np.c_[hour,s],"chord":np.c_[hour,residual,mask],
            "raw":np.c_[hour,raw,mask],"net":np.c_[hour,net,mask]}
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
        print(name,f["n"],{k:round(s["ba"]*100,4) for k,s in f["scores"].items()},f["attribution_delta_ci95"])


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--data",type=Path,default=Path("input"))
    p.add_argument("--out",type=Path,required=True)
    p.add_argument("--manifest",type=Path,default=Path("research/data/reference/bitstamp_source_manifest.json"))
    args=p.parse_args()
    run(args.data,args.out,args.manifest)

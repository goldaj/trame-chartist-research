"""SHOAL: open and completed causal price excursions"""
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

PROTOCOL="c4b2a26154b281fe5b4d225aee0b997ebb29b57c"
BASE=("hour","reverse","static")


def excursions(x,d):
    sign=np.sign(x)
    w=x.shape[1]
    run=x[:,0].copy()
    age=np.ones(len(x),dtype=int)
    best=np.zeros(len(x))
    moves=np.zeros(len(x),dtype=int)
    for k in range(1,w):
        jump=sign[:,k]!=sign[:,k-1]
        best=np.where(jump&(np.abs(run)>=np.abs(best)),run,best)
        age=np.where(jump,1,1+age)
        run=np.where(jump,x[:,k],run+x[:,k])
        moves+=jump
    return np.c_[sign[:,-1]*age/w,run/(w*d),best/(w*d),moves/(w-1)]


def code(x):
    visit=x[:,15:]
    d=np.maximum(.25,np.abs(np.diff(visit,axis=1)).sum(1))
    out=[[],[],[]]
    for w in (5,10,15):
        dis=visit-np.median(x[:,:w],axis=1)[:,None]
        out[0].append(excursions(dis,d))
        out[1].append(excursions(np.c_[dis[:,:-1][:,::-1],dis[:,-1]],d))
        out[2].append(np.c_[dis[:,-1]/d,dis.mean(1)/d,np.maximum(0,dis.max(1))/d,np.minimum(0,dis.min(1))/d])
    return tuple(np.column_stack(v) for v in out)


def describe(ts,close,mt,mp):
    times=ts[:,None]+60*np.arange(60)
    pos=np.minimum(np.searchsorted(mt,times),len(mt)-1)
    mask=np.all(mt[pos]==times,axis=1)&(np.abs(1e4*np.log(mp[pos[:,-1]]/close))<=1.)
    cr=mp[pos]
    x=1e4*np.log(cr/cr[:,:1])
    s,r,b=code(x)
    raw=dict(shoal=s,reverse=r,static=b,frugal=s[:,8:12])
    return {k:np.c_[np.where(mask[:,None],v,0.),mask] for k,v in raw.items()},mask


def check():
    check_rift()
    path=np.array([[2.,-2.,0.,1.,1.]])
    d=np.array([1.])
    np.testing.assert_array_equal(excursions(path,d),[[.4,.4,-.4,.75]])
    np.testing.assert_array_equal(excursions(-path,d),[[-.4,-.4,.4,.75]])
    rev=np.c_[path[:,:-1][:,::-1],path[:,-1]]
    np.testing.assert_array_equal(np.sort(path),np.sort(rev))
    assert np.any(excursions(path,d)!=excursions(rev,d))
    assert not excursions(path*0,d).any()
    t=np.arange(61)*60; p=100+np.random.default_rng(16).uniform(0,1,61)
    v,m=describe(np.array([0]),p[59:60],t,p)
    p[-1]*=43
    z,_=describe(np.array([0]),p[59:60],t,p)
    for k in v:
        np.testing.assert_array_equal(v[k],z[k])
    assert m[0]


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
    comparisons=[("shoal",b) for b in (*BASE,"whole","frugal")]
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
    inputs={"hour":hour,"whole":np.c_[hour,pv["whole"]],
            **{name:np.c_[hour,v] for name,v in features.items()}}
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
    years={name:int(sum(f["scores"]["shoal"]["ba"]>f["scores"][name]["ba"]
                       for f in folds.values())) for name in BASE}
    pooled["diagnostic"]=dict(years_positive=years,passes=bool(
        all(pooled["lower_corrected"]["shoal_vs_"+name]>0 for name in BASE)
        and years["reverse"]>=4))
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

"""WAKE: signed area between minute price and centered volume paths."""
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

PROTOCOL="9ca2a66dd55ceaf4954f4ed975a578ad2448978f"
BASE=("cut","instant","lag_one","shuffle")
PERM=np.random.default_rng(20261206).permutation(60)


def norm(x):
    l1=np.abs(x).sum(1,keepdims=True)
    return x/np.where(l1>0,l1,1.)


def area(r,v):
    cr=np.c_[np.zeros(len(r)),np.cumsum(r[:,:-1],axis=1)]
    cv=np.c_[np.zeros(len(v)),np.cumsum(v[:,:-1],axis=1)]
    return .5*(cr*v-cv*r).sum(1)


def joint(r,v):
    return norm(r),norm(v-v.mean(1,keepdims=True))


def references(ts,close,i,mt,mp,mv):
    times=ts[i,None]+60*np.arange(60)
    pos=np.minimum(np.searchsorted(mt,times),len(mt)-1)
    p=mp[pos]
    mask=np.all(mt[pos]==times,axis=1)&(np.abs(1e4*np.log(p[:,-1]/close[i]))<=1.)
    r,v=joint(np.c_[np.zeros(len(p)),np.log(p[:,1:]/p[:,:-1])],mv[pos])
    cols={"wake":area(r,v),"instant":(r*v).sum(1),
          "lag_one":(r[:,:-1]*v[:,1:]-v[:,:-1]*r[:,1:]).sum(1),"shuffle":area(r[:,PERM],v[:,PERM])}
    return {name:np.c_[np.where(mask,f,0.),mask] for name,f in cols.items()}


def check():
    check_cushion()
    rr=np.array([[1.,0.,-1.,0.]])
    u=np.array([[1.,2.,1.,0.]])
    w=np.array([[1.,0.,1.,2.]])
    a=u-u.mean(1,keepdims=True)
    b=w-w.mean(1,keepdims=True)
    assert sorted(zip(rr[0],a[0]))==sorted(zip(rr[0],b[0]))
    assert (rr*a).sum()==(rr*b).sum()==0
    assert area(rr,a)[0]==1 and area(rr,b)[0]==-1
    r,v=joint(rr,u)
    assert area(r,v)[0]==.25 and area(*joint(rr,w))[0]==-.25
    assert area(r[:,::-1],v[:,::-1])[0]==-.25
    mt=np.arange(61)*60
    ts=np.array([0])
    mp=100+np.sin(np.arange(61)*.3)
    mv=2+np.cos(np.arange(61)*.6)
    p=mp[[59]]
    q=references(ts,p,np.array([0]),mt,mp,mv)
    assert all(f[0,1]==1 for f in q.values())
    z=references(ts,p*3000,np.array([0]),mt,mp*3000,mv*21)
    for k in q:
        np.testing.assert_allclose(q[k],z[k],atol=1e-12)
    mp[-1]*=43
    mv[-1]*=70
    z=references(ts,p,np.array([0]),mt,mp,mv)
    for k in q:
        np.testing.assert_array_equal(q[k],z[k])
    keep=np.arange(61)!=13
    z=references(ts,p,np.array([0]),mt[keep],mp[keep],mv[keep])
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
    comparisons=[("wake",b) for b in (*BASE,"hour","whole")]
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
                               wake_joined=int(zs["wake"][score,1].sum()))
        for k,p in pp.items():
            all_preds[k].append(p)
        all_t.append(t[score]);all_y.append(y[score]);all_prior.append(np.full(score.sum(),prior))
    t,y,pri=map(np.concatenate,(all_t,all_y,all_prior))
    assert np.all(t[:-1]<t[1:])
    pp={k:np.concatenate(p) for k,p in all_preds.items()}
    pooled=summary(t,y,pri,pp)
    years={name:int(sum(f["scores"]["wake"]["ba"]>f["scores"][name]["ba"]
                       for f in folds.values())) for name in BASE}
    pooled["diagnostic"]=dict(years_positive=years,passes=bool(
        all(pooled["lower_corrected"]["wake_vs_"+name]>0 for name in BASE)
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

"""ORIEL: signed relative amplitude auxiliary labels for direction"""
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

PROTOCOL="6733d8ae0694e15c874ebe53e456b99542cfeb8a"
BASE=("whole","binary","noise")


def splitmix(t):
    x=(t//H1).astype(np.uint64)+np.uint64(20261206)+np.uint64(0x9E3779B97F4A7C15)
    x=(x^(x>>np.uint64(30)))*np.uint64(0xBF58476D1CE4E5B9)
    x=(x^(x>>np.uint64(27)))*np.uint64(0x94D049BB133111EB)
    return ((x^(x>>np.uint64(31)))>>np.uint64(63)).astype(int)


def magnitude(x,r):
    return np.abs(r)/np.maximum(.25,np.median(np.abs(x),axis=1))


def thresholds(m,y,train):
    return np.array([np.median(m[train&(y==k)]) for k in (0,1)])


def auxiliary(m,y,q):
    sign=y.astype(int)
    return 2*sign+(m>q[sign])


def prob(z):
    p=np.exp(z-z.max(1,keepdims=True))
    return p/p.sum(1,keepdims=True)


def fit(a,b,y,k):
    mean=a.mean(0)
    norm=np.maximum(1,a.std(0))
    x=np.c_[np.ones(len(a)),(a-mean)/norm]
    z=np.c_[np.ones(len(b)),(b-mean)/norm]
    freq=np.bincount(y,minlength=k)
    assert (freq>0).all()
    w=np.zeros((x.shape[1],k))
    prior=np.log(freq/freq.sum())
    w[0]=prior-prior.mean()
    step=1/(.5*np.linalg.eigvalsh(x.T@x/len(x))[-1]+.1)
    target=np.eye(k)[y]
    for _ in range(200):
        gradient=x.T@(prob(x@w)-target)/len(x)
        gradient[1:]+=.1*w[1:]
        w-=step*gradient
    return prob(z@w),float(np.abs(gradient).max())


def check():
    check_rift()
    rng=np.random.default_rng(20261206)
    x=rng.normal(size=(24,20))
    r=np.arange(24.)-12
    yy=r>0
    m=magnitude(x,r)
    q=thresholds(m,yy,np.arange(24)<21)
    a=auxiliary(m,yy,q)
    np.testing.assert_array_equal(a//2,yy)
    r[-2:]*=30
    np.testing.assert_array_equal(q,thresholds(magnitude(x,r),yy,np.arange(24)<21))
    k=np.random.default_rng(5).permutation(np.arange(24)%4)
    p,_=fit(x,x,k,4)
    np.testing.assert_allclose(p.sum(1),1.,atol=1e-14)
    assert (p>0).all()
    np.testing.assert_array_equal(splitmix(np.arange(24)*H1)[:10],splitmix(np.arange(10)*H1))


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
    comparisons=[("oriel",b) for b in (*BASE,"hour")]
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
    base=np.c_[hour,pv["whole"]]
    norm=magnitude(x,1e4*np.log(price[k[has]]/price[j[has]]))
    noise=2*y.astype(int)+splitmix(t)
    all_preds={k:[] for k in ("constant","hour","whole","oriel","binary","noise")}
    all_t,all_y,all_prior=[],[],[]
    folds={}
    for year in range(2017,2022):
        a,b=[int(np.datetime64(str(v),"s").astype(int)) for v in (year,year+1)]
        train=t<a-20*H1
        score=(t>=a)&(t<b)
        assert not (train&score).any() and t[train].max()+20*H1<t[score].min()
        prior=float(y[train].mean())
        pp={"constant":np.full(score.sum(),prior)}
        pp["hour"]=ridge(hour[train],hour[score],y[train])
        pp["whole"]=ridge(base[train],base[score],y[train])
        q=thresholds(norm,y,train)
        aux=auxiliary(norm,y,q)
        grad={}
        for name,lab,cls in (("oriel",aux,4),("binary",y.astype(int),2),("noise",noise,4)):
            p,g=fit(base[train],base[score],lab[train],cls)
            pp[name]=p[:,cls//2:].sum(1)
            grad[name]=g
        folds[str(year)]=summary(t[score],y[score],prior,pp)
        folds[str(year)].update(train_n=int(train.sum()),joined=int(usable[score].sum()),
            last_training_label=int(t[train].max()),prior=prior,thresholds=q.tolist(),last_grad_max=grad)
        for k,p in pp.items():
            all_preds[k].append(p)
        all_t.append(t[score]);all_y.append(y[score]);all_prior.append(np.full(score.sum(),prior))
    t,y,pri=map(np.concatenate,(all_t,all_y,all_prior))
    assert np.all(t[:-1]<t[1:])
    pp={k:np.concatenate(p) for k,p in all_preds.items()}
    pooled=summary(t,y,pri,pp)
    years={name:int(sum(f["scores"]["oriel"]["ba"]>f["scores"][name]["ba"]
                       for f in folds.values())) for name in BASE}
    pooled["diagnostic"]=dict(years_positive=years,passes=bool(
        all(pooled["lower_corrected"]["oriel_vs_"+name]>0 for name in BASE)
        and years["binary"]>=4))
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

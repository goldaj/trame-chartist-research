"""SWITCHBOARD: categorical transitions across aligned H1 price and volume."""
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



PROTOCOL="b3fa51be46efa76ef9ad3155330632e40d699d61"
BASE=("cut","additive","marginal","delayed")


def state(p,v,i):
    a=np.sign(p[i]-p[i-1]).astype(int)+1
    m=np.median(v[i[:,None]-np.arange(1,7)],axis=1)
    b=np.sign(v[i]-m).astype(int)+1
    return 3*a+b


def descriptors(p,v,i):
    return state(p,v,i),state(p,v,i-1),state(p,v,i-3)


def indicators(s):
    a,b=s//3,s%3
    return np.c_[a==0,a==2,b==0,b==2]


def features_for_fold(word,context,train):
    counts=np.bincount(9*context[train]+word[train],minlength=81).reshape(9,9)+1
    logp=np.log(counts/counts.sum(1,keepdims=True))
    a=logp[context,word]
    mirror=3*(2-word//3)+word%3
    return np.c_[-a,a-logp[context,mirror]]


def check():
    check_cushion()
    p=100.+np.arange(16)
    v=1.+np.arange(16)
    i=np.array([10])
    np.testing.assert_array_equal(descriptors(p,v,i),np.array([[8],[8],[8]]))
    p[-1]*=18.
    v[-1]*=15.
    np.testing.assert_array_equal(descriptors(p,v,i),np.array([[8],[8],[8]]))
    np.testing.assert_array_equal(descriptors(37*p,52*v,i),descriptors(p,v,i))
    w=np.array([8,8,2,8,2,8])
    c=np.array([2,2,2,2,2,1])
    train=np.arange(len(w))<3
    a=features_for_fold(w,c,train)
    np.testing.assert_allclose(a[3:,1],[np.log(1.5),-np.log(1.5),0.])
    np.testing.assert_allclose(a[5,0],np.log(9.))
    z=w.copy(); z[3:]=0
    np.testing.assert_array_equal(a[:3],features_for_fold(z,c,train)[:3])
    np.testing.assert_array_equal(a[4],features_for_fold(np.where(np.arange(len(w))==3,1,w),c,train)[4])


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
    comparisons=[("switchboard",b) for b in (*BASE,"hour","whole","small")]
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
    word,recent,delayed=descriptors(price,vol,j[has])
    add=np.c_[base,cc,indicators(word),indicators(recent)]
    root=np.c_[base,cc]
    all_preds={k:[] for k in ("constant","hour","whole","cut","additive","switchboard","marginal","delayed","small")}
    all_t,all_y,all_prior=[],[],[]
    folds={}
    for year in range(2017,2022):
        a,b=[int(np.datetime64(str(v),"s").astype(int)) for v in (year,year+1)]
        train=t<a-20*H1
        score=(t>=a)&(t<b)
        assert not (train&score).any() and t[train].max()+20*H1<t[score].min()
        prior=float(y[train].mean())
        pp={"constant":np.full(score.sum(),prior)}
        q=features_for_fold(word,recent,train)
        far=features_for_fold(word,delayed,train)
        marginal=features_for_fold(word,np.zeros(len(word),dtype=int),train)
        inputs={"hour":hour,"whole":base,"cut":root,"additive":add,"switchboard":np.c_[add,q],
                "marginal":np.c_[add,marginal],"delayed":np.c_[add,far],"small":np.c_[add,q[:,1]]}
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
    years={name:int(sum(f["scores"]["switchboard"]["ba"]>f["scores"][name]["ba"]
                       for f in folds.values())) for name in BASE}
    pooled["diagnostic"]=dict(years_positive=years,passes=bool(
        all(pooled["lower_corrected"]["switchboard_vs_"+name]>0 for name in BASE)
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

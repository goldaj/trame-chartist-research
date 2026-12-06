"""OPENWORD: residue of the cancellation grammar at the hour close."""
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



from research.s3r_exotic.braidloop import PAIR

PROTOCOL="b7b2494295925e0b98d04e42d2c45510f3929ad9"
BASE=("cut","net","queue","raw")


def shape(words, mode="stack"):
    n,w=words.shape
    arr=[]
    for word in words:
        pending=[]
        for j,z in enumerate(word):
            z=int(z)
            if not z:
                continue
            if mode=="stack" and pending and pending[-1][1]==-z:
                pending.pop()
            elif mode=="queue" and any(v==-z for _,v in pending):
                ix=next(k for k,(_,v) in enumerate(pending) if v==-z)
                pending.pop(ix)
            else:
                pending.append((j,z))
        assert sum(z for _,z in pending)==sum(word)
        arr.append((len(pending)/w,
                    sum(abs(z)==2 for _,z in pending)/w,
                    sum((1 if z>0 else -1)*(w-1-j) for j,z in pending)/(w*w),
                    (1 if pending[0][1]>0 else -1) if pending else 0))
    return np.asarray(arr,dtype=float)


def references(ts,close,i,mt,mp,x):
    times=ts[i,None]+60*np.arange(60)
    pos=np.minimum(np.searchsorted(mt,times),len(mt)-1)
    p=mp[pos]
    mask=np.all(mt[pos]==times,axis=1)&(np.abs(1e4*np.log(p[:,-1]/close[i]))<=1.)
    size=np.maximum(1e-8,np.median(np.abs(x[:,:-1]),axis=1)/np.sqrt(12.)/1e4)
    q=np.c_[close[i-1],p[:,4::5]]
    r=np.log(q[:,1:]/q[:,:-1])
    words=(np.sign(r)*(1+(np.abs(r)>size[:,None]))).astype(np.int8)
    base=np.c_[np.where(mask,words.sum(1)/24.,0.),mask]
    ans={"net":base}
    for name in ("openword","queue","raw"):
        f=shape(words,"stack" if name=="openword" else name)
        ans[name]=np.c_[base,np.where(mask[:,None],f,0.)]
    ans["small"]=ans["openword"][:,[0,1,4]]
    return ans


def check():
    check_cushion()
    np.testing.assert_array_equal(shape(PAIR),0.)
    a=np.array([[2,1,-2,-1]])
    assert shape(a)[0,0]==1
    np.testing.assert_array_equal(shape(a,"queue"),0.)
    np.testing.assert_array_equal(shape(np.array([[2,1,-1,2]])),[[.5,.5,3/16,1.]])
    mt=np.arange(121)*60
    ts=np.arange(2)*H1
    p=100+np.sin((np.arange(121)//3)*.3)
    h=p[np.arange(2)*60+59].copy()
    i=np.array([1])
    x=np.arange(20)[None,:]*.1
    a=references(ts,h,i,mt,p,x)
    assert a["net"][0,1]==1
    b=references(ts,h*3000,i,mt,p*3000,x)
    for k in a:
        np.testing.assert_array_equal(a[k],b[k])
    p[-1]*=43
    b=references(ts,h,i,mt,p,x)
    for k in a:
        np.testing.assert_array_equal(a[k],b[k])
    keep=np.arange(121)!=101
    b=references(ts,h,i,mt[keep],p[keep],x)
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
    comparisons=[("openword",b) for b in (*BASE,"hour","whole","small")]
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
    root=np.c_[base,cc]
    zs=references(ts,price,j[has],mt,mp,x)
    inputs={"hour":hour,"whole":base,"cut":root,**{name:np.c_[root,f] for name,f in zs.items()}}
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
    years={name:int(sum(f["scores"]["openword"]["ba"]>f["scores"][name]["ba"]
                       for f in folds.values())) for name in BASE}
    pooled["diagnostic"]=dict(years_positive=years,passes=bool(
        all(pooled["lower_corrected"]["openword_vs_"+name]>0 for name in BASE)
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

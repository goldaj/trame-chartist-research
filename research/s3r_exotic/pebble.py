"""PEBBLE: preserve information with a small ordinal alphabet."""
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



PROTOCOL="be19abeaf7edd0f0f57ced749a7c456f9b02cd5d"
BASE=("cut","uniform")
MARGIN={"cut":.002,"uniform":0.}


def quantize(root, train, k, uniform=False):
    out=root.copy()
    indices=[]
    for col in range(root.shape[1]):
        if 4<=col<8:
            continue
        x=root[train,col]
        if np.unique(x).size<=2:
            continue
        if uniform:
            lo,hi=np.quantile(x,[.05,.95])
            cut=np.linspace(lo,hi,k+1)[1:k]
        else:
            cut=np.quantile(x,np.arange(1,k)/k)
        out[:,col]=np.searchsorted(cut,root[:,col],side="right")
        indices.append(col)
    return out,indices


def check():
    check_cushion()
    a=np.tile(np.array([0.,0.,0.,1.,2.,3.,5.,12.])[:,None],(1,10))
    a[:,1]=17.
    a[:,8]=np.arange(8)%2
    partition=np.arange(8)<7
    z,cols=quantize(a,partition,4)
    np.testing.assert_array_equal(z[:,[1,4,5,6,7,8]],a[:,[1,4,5,6,7,8]])
    assert np.unique(z[:,0]).size<=4 and np.all(np.diff(z[:,0])>=0) and set(cols)=={0,2,3,9}
    np.testing.assert_array_equal(z[:3,0],1.)
    b=a.copy()
    b[-1]*=1000.
    np.testing.assert_array_equal(quantize(b,partition,4)[0][partition],z[partition])
    for k in (2,4,16):
        for u in (True,False):
            q,ix=quantize(a,partition,k,u)
            assert all(np.unique(q[:,i]).size<=k for i in ix)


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
    comparisons=[("pebble",b) for b in (*BASE,"hour","whole","small")]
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
    all_preds={k:[] for k in ("constant","hour","whole","cut","pebble","uniform","rich","small")}
    all_t,all_y,all_prior=[],[],[]
    folds={}
    for year in range(2017,2022):
        a,b=[int(np.datetime64(str(v),"s").astype(int)) for v in (year,year+1)]
        train=t<a-20*H1
        score=(t>=a)&(t<b)
        assert not (train&score).any() and t[train].max()+20*H1<t[score].min()
        prior=float(y[train].mean())
        pp={"constant":np.full(score.sum(),prior)}
        variants={}
        cardinality={}
        for name,k,uniform in (("pebble",4,False),("uniform",4,True),("rich",16,False),("small",2,False)):
            transformed,indices=quantize(root,train,k,uniform)
            variants[name]=transformed
            cardinality[name]=[int(np.unique(transformed[score,col]).size) for col in indices]
        inputs={"hour":hour,"whole":base,"cut":root,**variants}
        for name,f in inputs.items():
            pp[name]=ridge(f[train],f[score],y[train])
        folds[str(year)]=summary(t[score],y[score],prior,pp)
        folds[str(year)].update(train_n=int(train.sum()),joined=int(usable[score].sum()),last_training_label=int(t[train].max()),prior=prior,monitor_occupied_codes=cardinality)
        for k,p in pp.items():
            all_preds[k].append(p)
        all_t.append(t[score]);all_y.append(y[score]);all_prior.append(np.full(score.sum(),prior))
    t,y,pri=map(np.concatenate,(all_t,all_y,all_prior))
    assert np.all(t[:-1]<t[1:])
    pp={k:np.concatenate(p) for k,p in all_preds.items()}
    pooled=summary(t,y,pri,pp)
    years={name:int(sum(f["scores"]["pebble"]["ba"]>f["scores"][name]["ba"]-MARGIN[name]
                       for f in folds.values())) for name in BASE}
    pooled["diagnostic"]=dict(years_positive=years,passes=bool(
        all(pooled["lower_corrected"]["pebble_vs_"+name]>-MARGIN[name] for name in BASE)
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

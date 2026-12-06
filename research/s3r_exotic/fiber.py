"""FIBER: train-only grouped compression for an ENAMEL token"""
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

from research.s3r_exotic.enamel import describe,check as check_enamel

PROTOCOL="31800046c4051fbc5774f1fc60896f9b96790d53"
BASE=("global","mixed","raw","small")


def groups():
    return (np.arange(128).reshape(16,8).T,
            np.random.default_rng(20261206).permutation(128).reshape(8,16))


def whitened(a,b,am,bm,g,k):
    mu=a.mean(0)
    scale=np.maximum(.05,a.std(0))
    train=(a-mu)/scale
    test=(b-mu)/scale
    models=[]
    for idx in g:
        x=train[:,idx]
        e,v=np.linalg.eigh(x.T@x/len(x))
        order=np.argsort(e)[::-1][:k]
        models.append((idx,v[:,order]/np.sqrt(np.maximum(1.,e[order])),
                       float(e[order].sum()),float(e.sum())))
    matrices=[]
    for arr,m in ((train,am),(test,bm)):
        matrices.append(np.where(m[:,None],np.column_stack([arr[:,i]@v for i,v,*_ in models]),0.))
    return *matrices,mu,scale,models


def check():
    check_enamel()
    k,l=groups()
    assert k.shape==l.shape==(8,16)
    np.testing.assert_array_equal(k[0],np.arange(0,128,8))
    np.testing.assert_array_equal(np.sort(l.ravel()),np.arange(128))
    rng=np.random.default_rng(10)
    a,b=rng.normal(size=(80,128)),rng.normal(size=(12,128))
    am,bm=np.ones(80,dtype=bool),np.arange(12)>0
    z=whitened(a,b,am,bm,k,4)
    zz=whitened(a,-100*b,am,bm,k,4)
    assert z[0].shape==(80,32) and z[1].shape==(12,32)
    assert not z[1][0].any()
    for i in (0,2,3):
        np.testing.assert_array_equal(z[i],zz[i])
    for p,q in zip(z[4],zz[4]):
        np.testing.assert_array_equal(p[1],q[1])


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
    comparisons=[("fiber",b) for b in (*BASE,"whole","hour")]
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
    features,mask=describe(ts[j[has]],price[j[has]],mt,mp,mv)
    np.testing.assert_array_equal(mask,usable)
    raw=features["enamel"][:,:128]
    inputs={"hour":hour,"whole":np.c_[hour,pv["whole"]],
            "raw":np.c_[hour,features["enamel"]],"small":np.c_[hour,features["small"]]}
    semantic,mixed=groups()
    enc={"fiber":(semantic,4),"mixed":(mixed,4),"global":(np.arange(128)[None,:],32)}
    all_preds={k:[] for k in ("constant",*inputs,*enc)}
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
        variance={}
        for name,(g,k) in enc.items():
            aa,bb,_,_,bags=whitened(raw[train],raw[score],mask[train],mask[score],g,k)
            aa=np.c_[hour[train],aa,mask[train]]
            bb=np.c_[hour[score],bb,mask[score]]
            pp[name]=ridge(aa,bb,y[train])
            variance[name]=dict(dim=len(g)*k,retained=sum(b[2] for b in bags)/sum(b[3] for b in bags),
                                groups=[b[2]/b[3] if b[3]>0 else None for b in bags])
        folds[str(year)]=summary(t[score],y[score],prior,pp)
        folds[str(year)].update(train_n=int(train.sum()),joined=int(usable[score].sum()),
                               last_training_label=int(t[train].max()),prior=prior,variance=variance)
        for k,p in pp.items():
            all_preds[k].append(p)
        all_t.append(t[score]);all_y.append(y[score]);all_prior.append(np.full(score.sum(),prior))
    t,y,pri=map(np.concatenate,(all_t,all_y,all_prior))
    assert np.all(t[:-1]<t[1:])
    pp={k:np.concatenate(p) for k,p in all_preds.items()}
    pooled=summary(t,y,pri,pp)
    years={name:int(sum(f["scores"]["fiber"]["ba"]>f["scores"][name]["ba"]
                       for f in folds.values())) for name in BASE}
    pooled["diagnostic"]=dict(years_positive=years,passes=bool(
        all(pooled["lower_corrected"]["fiber_vs_"+name]>0 for name in BASE)
        and years["mixed"]>=4))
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

"""EPILOGUE: model two successive directions, score only the first."""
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

from research.s3r_exotic.oriel import fit,thresholds,magnitude,auxiliary

PROTOCOL="a12ee9f6c78248a1e9c34edc3ff2bba87a5ac443"
BASE=("cut","binary","permuted","amplitude")


def second_index(ts,idx):
    wanted=ts[idx]+H1
    j=np.minimum(np.searchsorted(ts,wanted),len(ts)-1)
    return j,ts[j]==wanted


def encode(y,next_y):
    return 2*y.astype(int)+(y==next_y)


def permute(y,hold):
    rng=np.random.default_rng(20261206)
    result=hold.copy()
    for c in (False,True):
        result[y==c]=rng.permutation(hold[y==c])
    return 2*y.astype(int)+result


def check():
    check_cushion()
    ts=np.array([0,1,2,4,5,6])*H1
    j,ok=second_index(ts,np.array([0,1,2,3,4,5]))
    np.testing.assert_array_equal(ok,[1,1,0,1,1,0])
    np.testing.assert_array_equal(j,[1,2,3,4,5,5])
    y=np.array([False,False,True,True])
    p=np.array([True,False,False,True])
    k=encode(y,p)
    np.testing.assert_array_equal(k,[0,1,2,3])
    np.testing.assert_array_equal(k//2,y)
    np.testing.assert_array_equal(np.bincount(permute(y,k%2)),np.bincount(k))
    x=np.arange(80.,dtype=float).reshape(20,4)/40
    price=np.arange(21.)*.1+100+np.sin(np.arange(21.))
    t=np.arange(21)*H1
    idx=np.arange(1,17)
    def learned(price):
        cor,ok=second_index(t,idx)
        assert ok.all()
        a=price[idx]>price[idx-1]
        q=encode(a,price[cor]>price[idx])
        return fit(x[:16],x[16:],q,4)[0]
    old=learned(price)
    price[18:]*=30
    np.testing.assert_array_equal(learned(price),old)
    np.testing.assert_allclose(old.sum(1),1.,atol=1e-14)
    assert np.all((old>0)&(old<1))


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
    comparisons=[("epilogue",b) for b in (*BASE,"hour","whole")]
    delta={a+"_vs_"+b:np.quantile(boot[a]-boot[b],[.025,.975]).tolist() for a,b in comparisons}
    corrected={a+"_vs_"+b:float(np.quantile(boot[a]-boot[b],.05/len(BASE))) for a,b in comparisons if b in BASE}
    return dict(scores=score,attribution_delta_ci95=delta,lower_corrected=corrected,n=len(y),months=len(months))



def run(folder,out,manifest):
    check()
    assert sha256(files(folder,"H1")[0].read_bytes()).hexdigest()==SOURCE
    minute_hashes=validate_minute_sources(folder,manifest)
    ts,price,vol=read("H1",folder)
    mt,mp,mv=read("M1",folder)
    j,target_index,has=cohort(ts,price,vol)
    t=ts[j[has]]+2*H1
    x=1e4*np.diff(np.log(price[j[has,None]+np.arange(-20,1)]),axis=1)
    y=price[target_index[has]]>price[j[has]]
    assert len(y)==78299
    o=fields(x,4)
    hour=np.c_[o,clock(t-H1)[:,:4]]
    pv,usable=pivot_describe(ts[j[has]],price[j[has]],mt,mp)
    features,mask=describe(ts[j[has]],price[j[has]],mt,mp)
    np.testing.assert_array_equal(mask,usable)
    base=np.c_[hour,pv["whole"]]
    cc=compact(features["cushion"])["post"]
    root=np.c_[base,cc]
    inputs={"hour":hour,"whole":base,"cut":root}
    all_preds={k:[] for k in ("constant",*inputs,"epilogue","binary","amplitude","permuted")}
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
        tri=np.flatnonzero(train)
        first=target_index[has][tri]
        second,ok=second_index(ts,first)
        done=tri[ok]
        assert np.all(ts[second[ok]]+H1<a) and (len(done)>0)
        first=first[ok]
        aux=encode(y[done],price[second[ok]]>price[first])
        qperm=permute(y[done],aux%2)
        np.testing.assert_array_equal(np.bincount(aux,minlength=4),np.bincount(qperm,minlength=4))
        r=1e4*np.log(price[first]/price[j[has][done]])
        m=magnitude(x[done],r)
        amp=auxiliary(m,y[done],thresholds(m,y[done],np.ones(len(done),dtype=bool)))
        grad={}
        for name,lab,cls in (("epilogue",aux,4),("binary",y[done].astype(int),2),
                             ("permuted",qperm,4),("amplitude",amp,4)):
            p,g=fit(root[done],root[score],lab,cls)
            pp[name]=p[:,cls//2:].sum(1)
            grad[name]=g
        folds[str(year)]=summary(t[score],y[score],prior,pp)
        folds[str(year)].update(train_n=int(train.sum()),joined=int(usable[score].sum()),
                               last_training_label=int(t[train].max()),prior=prior,
                               auxiliary_train_n=len(done),last_auxiliary_label=int(ts[second[ok]].max()+H1),
                               auxiliary_class_counts=np.bincount(aux,minlength=4).tolist(),last_grad_max=grad)
        for k,p in pp.items():
            all_preds[k].append(p)
        all_t.append(t[score]);all_y.append(y[score]);all_prior.append(np.full(score.sum(),prior))
    t,y,pri=map(np.concatenate,(all_t,all_y,all_prior))
    assert np.all(t[:-1]<t[1:])
    pp={k:np.concatenate(p) for k,p in all_preds.items()}
    pooled=summary(t,y,pri,pp)
    years={name:int(sum(f["scores"]["epilogue"]["ba"]>f["scores"][name]["ba"]
                       for f in folds.values())) for name in BASE}
    pooled["diagnostic"]=dict(years_positive=years,passes=bool(
        all(pooled["lower_corrected"]["epilogue_vs_"+name]>0 for name in BASE)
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

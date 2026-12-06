"""TESSERACT: nested frequency lexicons on four hourly ranks."""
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



PROTOCOL="6e5b72a17f5c870aa1bf06cbb8947e34ed11b8f9"
BASE=("cut","lex16","lex256","null4096")


def codes(x,fit):
    cut=np.quantile(x[fit],np.arange(1,8)/8.,axis=0)
    return (x[:,None,:]>=cut[None,:,:]).sum(1)


def label(digits,k):
    return digits@np.array([k**3,k*k,k,1])


def dictionary(d,y,train,score,rotate=False):
    yy=y.copy()
    if rotate:
        yy[train]=np.roll(y[train],168)
    prior=float(y[train].mean())
    result={}
    use={}
    post=None
    for k in (2,4,8):
        h=label(d//(8//k),k)
        c=np.bincount(h[train],minlength=k**4)
        w=np.bincount(h[train],weights=yy[train],minlength=k**4)
        if post is None:
            parent=np.full(k**4,prior)
        else:
            axes=np.array(np.unravel_index(np.arange(k**4),(k,k,k,k))).T
            parent=post[label(axes//2,k//2)]
        post=(w+8.*parent)/(c+8.)
        a=h[score]
        cs=c[a]
        result["lex"+str(k**4)]=post[a]
        use[str(k**4)]={"train_observed":int((c>0).sum()),"score_observed":int(np.unique(a).size),
            "train_count_buckets_score":{name:int(mask.sum()) for name,mask in
                                        zip(("0","1","2-4","5+"),(cs==0,cs==1,(cs>=2)&(cs<=4),cs>=5))}}
    return result,use


def check():
    check_cushion()
    v=np.tile(np.r_[0.,0.,0.,1.,2.,3.,5.,8.][:,None],(1,4))
    t=np.arange(len(v))<7
    d=codes(v,t)
    assert np.all(d[0]==2) and np.all(d[-1]==7)
    np.testing.assert_array_equal(d//4,(d//2)//2)
    y=np.array([1,1,0,1,0,0,1,0],dtype=bool)
    z=np.r_[np.zeros((4,4),dtype=int),np.array([[2,2,2,2]])]
    a=np.arange(5)<4
    x=np.array([1,1,1,0,1],dtype=bool)
    p,u=dictionary(z,x,a,~a)
    assert u["4096"]["train_count_buckets_score"]["0"]==1
    np.testing.assert_array_equal(p["lex4096"],p["lex256"])
    changed=y.copy();changed[-1]=True
    v2=v.copy();v2[-1]*=17
    f2,_=dictionary(codes(v2,t),changed,t,~t)
    f1,_=dictionary(d,y,t,~t)
    for k in f1:
        np.testing.assert_array_equal(f1[k],f2[k])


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
    comparisons=[("lex4096",b) for b in (*BASE,"hour","whole")]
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
    all_preds={k:[] for k in ("constant","hour","whole","cut","lex4096","lex16","lex256","null4096","linear")}
    all_t,all_y,all_prior=[],[],[]
    folds={}
    for year in range(2017,2022):
        a,b=[int(np.datetime64(str(v),"s").astype(int)) for v in (year,year+1)]
        train=t<a-20*H1
        score=(t>=a)&(t<b)
        assert not (train&score).any() and t[train].max()+20*H1<t[score].min()
        prior=float(y[train].mean())
        pp={"constant":np.full(score.sum(),prior)}
        for name,f in {"hour":hour,"whole":base,"cut":root}.items():
            pp[name]=ridge(f[train],f[score],y[train])
        pp["linear"]=ridge(o[train],o[score],y[train])
        d=codes(o,train)
        tabs,occupation=dictionary(d,y,train,score)
        null,_=dictionary(d,y,train,score,True)
        pp.update(tabs)
        pp["null4096"]=null["lex4096"]
        folds[str(year)]=summary(t[score],y[score],prior,pp)
        folds[str(year)].update(train_n=int(train.sum()),joined=int(usable[score].sum()),
            last_training_label=int(t[train].max()),prior=prior,occupancy=occupation)
        for k,p in pp.items():
            all_preds[k].append(p)
        all_t.append(t[score]);all_y.append(y[score]);all_prior.append(np.full(score.sum(),prior))
    t,y,pri=map(np.concatenate,(all_t,all_y,all_prior))
    assert np.all(t[:-1]<t[1:])
    pp={k:np.concatenate(p) for k,p in all_preds.items()}
    pooled=summary(t,y,pri,pp)
    years={name:int(sum(f["scores"]["lex4096"]["ba"]>f["scores"][name]["ba"]
                       for f in folds.values())) for name in BASE}
    pooled["diagnostic"]=dict(years_positive=years,passes=bool(
        all(pooled["lower_corrected"]["lex4096_vs_"+name]>0 for name in BASE)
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

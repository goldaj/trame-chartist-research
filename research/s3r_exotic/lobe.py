"""LOBE: chronological out-of-fold semantic readout heads"""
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

from research.s3r_exotic.fiber import groups

PROTOCOL="b270c69d73aec10189f8defbf65cfad11899f037"
BASE=("mixed","small_local","anchor_local")


def at(year):
    return int(np.datetime64(str(year),"s").astype(int))


def inner_indices(t,train,year):
    spans=[]
    for yr in range(year-3,year):
        a,b=at(yr),at(yr+1)
        fit=train&(t<a-20*H1)
        val=train&(t>=a)&(t<b)
        assert not (fit&val).any() and t[fit].max()+20*H1<t[val].min()
        spans.append((fit,val))
    return spans


def head(x,mask,y,train,score,group):
    pp=[]
    for cols in group:
        f=np.c_[x[:,cols],mask]
        p=ridge(f[train],f[score],y[train])-y[train].mean()
        pp.append(np.where(mask[score],10*p,0.))
    return np.column_stack(pp)


def layers(t,raw,mi,y,train,score,year,group):
    oof=[]
    indices=[]
    for fit,val in inner_indices(t,train,year):
        oof.append(head(raw,mi,y,fit,val,group))
        indices.append(np.flatnonzero(val))
    idx=np.concatenate(indices)
    assert np.all(idx[1:]>idx[:-1]) and train[idx].all()
    return idx,np.vstack(oof),head(raw,mi,y,train,score,group)


def check():
    check_enamel()
    a,b=groups()
    assert a.shape==b.shape==(8,16)
    rng=np.random.default_rng(20261206)
    t=np.concatenate([at(yr)+24*H1*np.arange(28) for yr in range(2013,2018)])
    year=2017
    f=t<at(year)-20*H1
    s=t>=at(year)
    x=rng.normal(size=(len(t),128))
    y=rng.random(len(t))>.5
    m=np.arange(len(t))%19>0
    z=layers(t,x,m,y,f,s,year,a)
    y[s]=~y[s]
    zz=layers(t,x,m,y,f,s,year,a)
    for u,v in zip(z,zz):
        np.testing.assert_array_equal(u,v)
    assert not z[1][~m[z[0]]].any() and not z[2][~m[s]].any()
    f2,v2=inner_indices(t,f,year)[0]
    h=head(x,m,y,f2,v2,a)
    y[~f2]=~y[~f2]
    np.testing.assert_array_equal(h,head(x,m,y,f2,v2,a))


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
    comparisons=[("lobe",b) for b in (*BASE,"whole","hour","raw","small")]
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
    enc={"lobe":semantic,"mixed":mixed}
    all_preds={k:[] for k in ("constant",*inputs,*enc,"small_local","anchor_local")}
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
        for name,g in enc.items():
            idx,aa,bb=layers(t,raw,mask,y,train,score,year,g)
            aa=np.c_[hour[idx],mask[idx],aa]
            bb=np.c_[hour[score],mask[score],bb]
            pp[name]=ridge(aa,bb,y[idx])
        pp["small_local"]=ridge(inputs["small"][idx],inputs["small"][score],y[idx])
        anchor=np.c_[hour,mask]
        pp["anchor_local"]=ridge(anchor[idx],anchor[score],y[idx])
        folds[str(year)]=summary(t[score],y[score],prior,pp)
        folds[str(year)].update(train_n=int(train.sum()),joined=int(usable[score].sum()),
                               last_training_label=int(t[train].max()),prior=prior,
                               meta_n=len(idx),internal_n=[int(v.sum()) for _,v in inner_indices(t,train,year)])
        for k,p in pp.items():
            all_preds[k].append(p)
        all_t.append(t[score]);all_y.append(y[score]);all_prior.append(np.full(score.sum(),prior))
    t,y,pri=map(np.concatenate,(all_t,all_y,all_prior))
    assert np.all(t[:-1]<t[1:])
    pp={k:np.concatenate(p) for k,p in all_preds.items()}
    pooled=summary(t,y,pri,pp)
    years={name:int(sum(f["scores"]["lobe"]["ba"]>f["scores"][name]["ba"]
                       for f in folds.values())) for name in BASE}
    pooled["diagnostic"]=dict(years_positive=years,passes=bool(
        all(pooled["lower_corrected"]["lobe_vs_"+name]>0 for name in BASE)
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

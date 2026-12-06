"""GATE: volatility-conditioned rank readout"""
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

from research.s3r_exotic.pivot import check as check_pivot

PROTOCOL="12ad428e6e4af3d1fa48ae6a6a61bb15e5d4686e"
BASE=("main","duplicate","delay")


def volatility(ts,lp,i,lag):
    offsets=np.arange(-54-lag,1-lag)
    p=np.maximum(0,i[:,None]+offsets)
    valid=np.all(ts[p]==ts[i,None]+H1*offsets,axis=1)
    r=1e4*np.abs(np.diff(lp[p],axis=1))
    a=np.maximum(.25,r[:,-6:].mean(1))
    b=np.maximum(.25,r[:,:-6].mean(1))
    return np.where(valid,np.clip(np.log(a/b),-2,2)/2,0),valid


def encode(base,r,g,shift):
    gg,valid=g
    ss,valid_shift=shift
    main=np.c_[base,r,gg,ss,valid,valid_shift]
    r=r[:,:3]
    return {"main":main,"gate":np.c_[main,r*gg[:,None],r*np.abs(gg[:,None])],
            "delay":np.c_[main,r*ss[:,None],r*np.abs(ss[:,None])],"duplicate":np.c_[main,r,r]}


def check():
    check_pivot()
    t=np.arange(100)*H1
    lp=np.arange(100,dtype=float)*.01
    i=np.array([90])
    np.testing.assert_allclose(volatility(t,lp,i,0)[0],0.,atol=1e-14)
    lp[90]+=.1
    a,m=volatility(t,lp,i,0)
    b,n=volatility(t,lp,i,24)
    assert a[0]>0 and m[0] and n[0]
    np.testing.assert_allclose(b,0.,atol=1e-14)
    lp[-1]+=10
    np.testing.assert_array_equal(volatility(t,lp,i,0)[0],a)
    np.testing.assert_allclose(volatility(t,lp+np.log(3000.),i,0)[0],a,atol=1e-14)
    t[70:]+=H1
    g,valid=volatility(t,lp,i,0)
    assert not g[0] and not valid[0]
    z=encode(np.zeros((1,8)),np.array([[1.,2.,3.,1.]]),(a,m),(b,n))
    assert z["gate"].shape==z["delay"].shape==z["duplicate"].shape and z["gate"].shape[1]==22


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
    comparisons=[("gate",b) for b in (*BASE,"hour","whole")]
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
    i=j[has]
    lp=np.log(price)
    inputs={"hour":hour,"whole":np.c_[hour,pv["whole"]],
            **encode(hour,pv["whole"],volatility(ts,lp,i,0),volatility(ts,lp,i,24))}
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
    years={name:int(sum(f["scores"]["gate"]["ba"]>f["scores"][name]["ba"]
                       for f in folds.values())) for name in BASE}
    pooled["diagnostic"]=dict(years_positive=years,passes=bool(
        all(pooled["lower_corrected"]["gate_vs_"+name]>0 for name in BASE)
        and years["delay"]>=4))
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

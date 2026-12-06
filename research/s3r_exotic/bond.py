"""BOND: joint shock-aligned and wick geometry with matched controls"""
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

from research.s3r_exotic.wick import read_ohlc,describe as wick_describe,check as check_wick
from research.s3r_exotic.cut import check as check_cut
from research.s3r_exotic.cushion import describe as cushion_describe
from research.s3r_exotic.ember import compact

PROTOCOL="cfae327fe578a6fc12c515eb0a37e185cf649044"
BASE=("cut","wick","pseudo","rolled","repeat")


def combine(base,c,w):
    x=c[:,:9]
    duplicate=np.c_[x,x[:,:3],w["wick"][:,-1]]
    return {"whole":base,"cut":np.c_[base,c],"wick":np.c_[base,w["wick"]],
            "bond":np.c_[base,c,w["wick"]],"pseudo":np.c_[base,c,w["pseudo"]],
            "rolled":np.c_[base,c,w["rolled"]],"repeat":np.c_[base,c,duplicate]}


def check():
    check_wick()
    check_cut()
    base=np.zeros((3,12))
    a=np.tile(np.arange(10,dtype=float),(3,1))
    w=np.tile(np.arange(13,dtype=float),(3,1))
    a[:,-1]=[1,0,1]
    w[:,-1]=[1,0,0]
    a[1]=0.
    w[1:]=0.
    q=combine(base,a,{k:w for k in ("wick","pseudo","rolled")})
    assert q["bond"].shape==q["repeat"].shape==(3,35)
    np.testing.assert_array_equal(q["bond"][:,21],a[:,-1])
    np.testing.assert_array_equal(q["bond"][:,-1],w[:,-1])
    np.testing.assert_array_equal(q["repeat"][:,22:],np.c_[a[:,:9],a[:,:3],w[:,-1]])
    assert not q["bond"][1].any() and not q["bond"][2,22:].any()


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
    comparisons=[("bond",b) for b in (*BASE,"hour","blend")]
    delta={a+"_vs_"+b:np.quantile(boot[a]-boot[b],[.025,.975]).tolist() for a,b in comparisons}
    corrected={a+"_vs_"+b:float(np.quantile(boot[a]-boot[b],.05/len(BASE))) for a,b in comparisons if b in BASE}
    return dict(scores=score,attribution_delta_ci95=delta,lower_corrected=corrected,n=len(y),months=len(months))



def run(folder,out,manifest):
    check()
    assert sha256(files(folder,"H1")[0].read_bytes()).hexdigest()==SOURCE
    minute_hashes=validate_minute_sources(folder,manifest)
    ts,price,vol=read("H1",folder)
    mt,ohlc=read_ohlc(folder)
    mp=ohlc[:,3]
    j,k,has=cohort(ts,price,vol)
    t=ts[j[has]]+2*H1
    x=1e4*np.diff(np.log(price[j[has,None]+np.arange(-20,1)]),axis=1)
    y=price[k[has]]>price[j[has]]
    assert len(y)==78299
    o=fields(x,4)
    hour=np.c_[o,clock(t-H1)[:,:4]]
    pv,usable=pivot_describe(ts[j[has]],price[j[has]],mt,mp)
    w,mask=wick_describe(ts[j[has]],price[j[has]],mt,ohlc)
    shock,cm=cushion_describe(ts[j[has]],price[j[has]],mt,mp)
    np.testing.assert_array_equal(usable,cm)
    assert np.all(~mask|usable)
    base=np.c_[hour,pv["whole"]]
    inputs={"hour":hour,**combine(base,compact(shock["cushion"])["post"],w)}
    all_preds={k:[] for k in ("constant",*inputs,"blend")}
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
        pp["blend"]=.5*(pp["cut"]+pp["wick"])
        folds[str(year)]=summary(t[score],y[score],prior,pp)
        folds[str(year)].update(train_n=int(train.sum()),joined=int(usable[score].sum()),ohlc=int(mask[score].sum()),last_training_label=int(t[train].max()),prior=prior)
        for k,p in pp.items():
            all_preds[k].append(p)
        all_t.append(t[score]);all_y.append(y[score]);all_prior.append(np.full(score.sum(),prior))
    t,y,pri=map(np.concatenate,(all_t,all_y,all_prior))
    assert np.all(t[:-1]<t[1:])
    pp={k:np.concatenate(p) for k,p in all_preds.items()}
    pooled=summary(t,y,pri,pp)
    years={name:int(sum(f["scores"]["bond"]["ba"]>f["scores"][name]["ba"]
                       for f in folds.values())) for name in BASE}
    pooled["diagnostic"]=dict(years_positive=years,passes=bool(
        all(pooled["lower_corrected"]["bond_vs_"+name]>0 for name in BASE)
        and min(years["cut"],years["wick"])>=4))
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

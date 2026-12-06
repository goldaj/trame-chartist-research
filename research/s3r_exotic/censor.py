"""CENSOR: masking the last minutes before an otherwise fixed H1 target."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.s3r_exotic.dr8 import H1,SOURCE,read,files,cohort,month,confusion,ba
from research.s3r_exotic.orbit import fields,ridge
from research.s3r_exotic.tide import clock

from research.s3r_exotic.rift import join,validate_minute_sources,check as check_rift

from research.s3r_exotic.pivot import describe as pivot_describe,paired

from research.s3r_exotic.cushion import describe,encode,check as check_cushion
from research.s3r_exotic.ember import compact

PROTOCOL="d4fb8ce78c840226a05c0600fa656ccce10a4f39"
BASE=("min1","min5","min15")


def truncate(ts,prev,mt,mp,remove):
    n=60-remove
    times=ts[:,None]+60*np.arange(n)
    j=np.minimum(np.searchsorted(mt,times),len(mt)-1)
    q=mp[j]
    ok=np.all(mt[j]==times,axis=1)&np.isfinite(q).all(1)&(q>0).all(1)
    q=np.where(ok[:,None],q,prev[:,None])
    terminal=q[:,-1]
    path=np.c_[q,np.repeat(terminal[:,None],remove,axis=1)]
    ret=1e4*np.log(path[:,1:]/path[:,:-1])
    pv=np.column_stack([paired(ret[:,-2*w:-w],ret[:,-w:])[4] for w in (5,10,20)])
    f=encode(ret)[0]
    return terminal,np.c_[pv,ok],compact(np.c_[f,ok])["post"]


def check():
    check_cushion()
    mt=np.arange(61)*60
    p=100+np.sin(np.arange(61)*.1)
    prev=np.array([100.])
    a=truncate(np.array([0]),prev,mt,p,5)
    z=p.copy()
    z[55:]*=41
    b=truncate(np.array([0]),prev,mt,z,5)
    for x,y in zip(a,b):
        np.testing.assert_array_equal(x,y)
    keep=np.arange(61)!=13
    c=truncate(np.array([0]),prev,mt[keep],p[keep],5)
    np.testing.assert_array_equal(c[0],prev)
    assert not c[1].any() and not c[2].any()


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
    comparisons=[("cut",b) for b in (*BASE,"hour","whole","only_shape","only_h1")]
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
    h=clock(t-H1)[:,:4]
    cut=np.c_[base,cc]
    inputs={"hour":hour,"whole":base,"cut":cut}
    idx=j[has]
    old=price[idx-1]
    for missing in (1,5,15):
        terminal,short_pv,short_cc=truncate(ts[idx],old,mt,mp,missing)
        ret=x.copy()
        ret[:,-1]=1e4*(np.log(terminal)-np.log(old))
        short_hour=np.c_[fields(ret,4),h]
        inputs["min"+str(missing)]=np.c_[short_hour,short_pv,short_cc]
        if missing==5:
            inputs["only_shape"]=np.c_[hour,short_pv,short_cc]
            inputs["only_h1"]=np.c_[short_hour,pv["whole"],cc]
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
    with np.load(Path("exotic54/private_predictions.npz"),allow_pickle=False) as ref:
        for aa,bb in ((t,ref["t"]),(y,ref["y"]),(pri,ref["prior"]),(pp["cut"],ref["cut"])):
            np.testing.assert_array_equal(aa,bb)
    pooled=summary(t,y,pri,pp)
    years={name:int(sum(f["scores"]["cut"]["ba"]>f["scores"][name]["ba"]
                       for f in folds.values())) for name in BASE}
    pooled["diagnostic"]=dict(years_positive=years,passes=bool(
        all(pooled["lower_corrected"]["cut_vs_"+name]>0 for name in BASE)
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

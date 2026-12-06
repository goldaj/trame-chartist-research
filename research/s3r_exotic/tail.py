"""TAIL: a compact reconstruction of the last five minutes."""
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
from research.s3r_exotic.censor import truncate,check as censor_check

PROTOCOL="7c199ebc6d917daa34575cb0d2e6d942a32e5b4f"
BASE=("cut","early","rotation")


def encode_tail(r,v,den):
    total=v.sum(1)
    signed=np.divide((np.sign(r)*v).sum(1),total,out=np.zeros(len(v)),where=total>0.)
    return np.c_[r.sum(1)/den,r[:,-1]/den,np.sign(r).mean(1),signed]


def refs(ts,close,mt,mp,mv):
    times=ts[:,None]+60*np.arange(60)
    pos=np.minimum(np.searchsorted(mt,times),len(mt)-1)
    c=mp[pos]
    ok=np.all(mt[pos]==times,axis=1)&(np.abs(1e4*np.log(c[:,-1]/close))<=1.)
    r=1e4*np.log(c[:,1:]/c[:,:-1])
    v=mv[pos[:,1:]]
    den=np.maximum(.25,np.abs(r).sum(1))
    out={}
    for name,st,en,rot in (("tail",-5,None,0),("early",-10,-5,0),("rotation",-5,None,2)):
        a=r[:,st:en];b=v[:,st:en]
        good=ok&(np.isfinite(b)&(b>=0)).all(1)
        p=encode_tail(np.roll(a,rot,axis=1),np.roll(np.where(good[:,None],b,0.),rot,axis=1),den)
        out[name]=np.where(good[:,None],p,0.)
    out["small"]=out["tail"][:,:2]
    return out


def check():
    censor_check()
    r=np.array([[1.,-2.,3.,1.,-1.]])
    v=np.array([[1.,2.,3.,4.,5.]])
    a=encode_tail(r,v,np.array([20.]))
    b=encode_tail(np.roll(r,2,axis=1),np.roll(v,2,axis=1),np.array([20.]))
    np.testing.assert_array_equal(a[:,[0,2,3]],b[:,[0,2,3]])
    assert a[0,1]!=b[0,1]
    mt=np.arange(61)*60
    p=100+np.sin(np.arange(61)*.1)
    vol=3.+np.cos(np.arange(61)*.4)
    a=refs(np.array([0]),p[[59]],mt,p,vol)
    q=p.copy();q[60]*=40
    b=refs(np.array([0]),p[[59]],mt,q,vol*4)
    for k in a:
        np.testing.assert_array_equal(a[k],b[k])
    keep=np.arange(61)!=13
    assert all(not x.any() for x in refs(np.array([0]),p[[59]],mt[keep],p[keep],vol[keep]).values())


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
    comparisons=[("tail",b) for b in (*BASE,"hour","whole","small")]+[("restore",b) for b in ("min5","cut")]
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
    for missing in (5,):
        terminal,short_pv,short_cc=truncate(ts[idx],old,mt,mp,missing)
        ret=x.copy()
        ret[:,-1]=1e4*(np.log(terminal)-np.log(old))
        short_hour=np.c_[fields(ret,4),h]
        inputs["min"+str(missing)]=np.c_[short_hour,short_pv,short_cc]
    a=refs(ts[idx],price[idx],mt,mp,mv)
    inputs.update({k:np.c_[cut,b] for k,b in a.items()})
    inputs["restore"]=np.c_[inputs["min5"],a["tail"]]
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
    with np.load(Path("exotic115/private_predictions.npz"),allow_pickle=False) as ref:
        np.testing.assert_array_equal(pp["min5"],ref["min5"])
    pooled=summary(t,y,pri,pp)
    years={name:int(sum(f["scores"]["tail"]["ba"]>f["scores"][name]["ba"]
                       for f in folds.values())) for name in BASE}
    pooled["diagnostic"]=dict(years_positive=years,passes=bool(
        all(pooled["lower_corrected"]["tail_vs_"+name]>0 for name in BASE)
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

"""CHORUS: cross-scale rank agreement with matched shape controls"""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.s3r_exotic.dr8 import H1,SOURCE,read,files,cohort,month,confusion,ba
from research.s3r_exotic.orbit import fields,ridge
from research.s3r_exotic.tide import clock

from research.s3r_exotic.rift import join,validate_minute_sources,check as check_rift

PROTOCOL="32602856dfab0927d3224cbdb5405f075915527e"


from research.s3r_exotic.pivot import describe,check as check_pivot

BASE=("whole","marginal","rotated")


def cross(r,t):
    alt=np.where(t//86400%2==0,1,-1)
    agree,rotated=[],[]
    for i,j in ((0,1),(0,2),(1,2)):
        a,b=r[:,i],r[:,j]
        xy=r[:,[i,j]]
        agree.append(np.where((a*b>0)[:,None],xy,0.))
        rotated.append(np.where((a*b*alt>0)[:,None],xy,0.))
    marginal=np.stack((r*np.abs(r),r**3),axis=-1).reshape(len(r),6)
    return np.column_stack(agree),marginal,np.column_stack(rotated)


def check():
    check_pivot()
    fixture=np.tile([.5,.25,-.25],(2,1))
    t=np.array([0,86400])
    a,m,b=cross(fixture,t)
    for u,v in zip((a,m,b),cross(-fixture,t)):
        np.testing.assert_array_equal(u,-v)
    np.testing.assert_array_equal(b[0],a[0])
    np.testing.assert_array_equal(a[1],[.5,.25,0.,0.,0.,0.])
    np.testing.assert_array_equal(b[1],[0.,0.,.5,-.25,.25,-.25])
    assert not any(v.any() for v in cross(fixture*0,t))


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
    comparisons=[("chorus",b) for b in (*BASE,"hour","sorted")]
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
    (r,_,s),complete,usable=join(ts[j[has]],price[j[has]],mt,mp,mv)
    features,mask=describe(ts[j[has]],price[j[has]],mt,mp)
    np.testing.assert_array_equal(mask,usable)
    np.testing.assert_array_equal(features["active"],s[:,[3,7,11,12]])
    whole=features["whole"]
    base=np.c_[hour,whole]
    chorus,marginal,rotated=cross(whole[:,:3],t-H1)
    inputs={"hour":hour,"sorted":np.c_[hour,s],"whole":base,
            "chorus":np.c_[base,chorus],"marginal":np.c_[base,marginal],"rotated":np.c_[base,rotated]}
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
    years={name:int(sum(f["scores"]["chorus"]["ba"]>f["scores"][name]["ba"]
                       for f in folds.values())) for name in BASE}
    pooled["diagnostic"]=dict(years_positive=years,passes=bool(
        all(pooled["lower_corrected"]["chorus_vs_"+name]>0 for name in BASE)
        and years["whole"]>=4))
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

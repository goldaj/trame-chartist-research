"""CUT: shock-anchored recovery versus independently matched closing lengths"""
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

PROTOCOL="bab858efabeab9cb8e0a690b3b2cb03e325dd536"
BASE=("whole","fixed","hashed")
WIDTHS=(10,20,40)


def splitmix(t):
    x=(t//H1).astype(np.uint64)+np.uint64(20261206)+np.uint64(0x9E3779B97F4A7C15)
    x=(x^(x>>np.uint64(30)))*np.uint64(0xBF58476D1CE4E5B9)
    x=(x^(x>>np.uint64(27)))*np.uint64(0x94D049BB133111EB)
    return x^(x>>np.uint64(31))


def lengths(t,age,fit):
    samples=np.sort(age[fit])
    assert len(samples)>0
    return (np.full(len(t),int(np.rint(np.median(samples)))),samples[splitmix(t)%len(samples)])


def suffix(t,base,r,train,score):
    x=base[:,:15].reshape(len(t),3,5)
    nonzero=x[:,:,0]!=0
    mask=base[:,-1:]
    right={}
    stats=[]
    fixed=[]
    hashed=[]
    for i,w in enumerate(WIDTHS):
        ft,at,dt=x[:,i,:3].T
        aa=np.rint(w*at).astype(int)
        f,h=lengths(t,aa,train&nonzero[:,i])
        sub=r[:,-w:]
        d=np.maximum(.25,np.abs(sub).sum(1))
        valid=nonzero[:,i]
        tail=np.c_[np.zeros(len(t)),np.cumsum(sub[:,::-1],axis=1)]
        row=np.arange(len(t))
        fixed.append(np.c_[ft,at,np.where(valid,tail[row,f]/d,0.)])
        hashed.append(np.c_[ft,at,np.where(valid,tail[row,h]/d,0.)])
        s=score&valid
        stats.append(dict(width=w,train_median=int(f[0]),real_median=float(np.median(aa[s])),
                          hashed_median=float(np.median(h[s])),
                          histogram_l1=float(np.abs(np.bincount(aa[s],minlength=w)-np.bincount(h[s],minlength=w)).sum()/s.sum())))
    right["cut"]=np.c_[x[:,:,:3].reshape(len(t),9),mask]
    right["repeat"]=np.c_[x[:,:,[0,1,0]].reshape(len(t),9),mask]
    right["fixed"]=np.c_[np.column_stack(fixed),mask]
    right["hashed"]=np.c_[np.column_stack(hashed),mask]
    return right,stats


def align(ts,mt,mp):
    times=ts[:,None]+60*np.arange(60)
    pos=np.minimum(np.searchsorted(mt,times),len(mt)-1)
    c=mp[pos]
    return 1e4*np.log(c[:,1:]/c[:,:-1])


def check():
    check_cushion()
    t=np.arange(100)*H1
    a=np.arange(100)%6+4
    f=t<40*H1
    x,y=lengths(t,a,f)
    a[~f]+=3
    for v,z in zip((x,y),lengths(t,a,f)):
        np.testing.assert_array_equal(v,z)
    q=np.tile(np.array([1.,.4,2.,0.,0.]),(100,3))
    rr=np.tile(np.arange(59.),(100,1))
    v,_=suffix(t,np.c_[q,np.ones(100)],rr,f,~f)
    np.testing.assert_allclose(v["fixed"][:,2],rr[0,-4:].sum()/rr[0,-10:].sum())
    q[-1]=0
    v,_=suffix(t,np.c_[q,np.r_[np.ones(99),0]],rr,f,~f)
    assert all(not m[-1].any() for m in v.values())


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
    comparisons=[("cut",b) for b in (*BASE,"hour","cushion","repeat")]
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
    inputs={"hour":hour,"whole":base,"cushion":np.c_[base,features["cushion"]]}
    mr=align(ts[j[has]],mt,mp)
    all_preds={k:[] for k in ("constant",*inputs,"cut","fixed","hashed","repeat")}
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
        extra,stats=suffix(t,features["cushion"],mr,train,score)
        for name,v in extra.items():
            f=np.c_[base,v]
            pp[name]=ridge(f[train],f[score],y[train])
        folds[str(year)]=summary(t[score],y[score],prior,pp)
        folds[str(year)].update(train_n=int(train.sum()),joined=int(usable[score].sum()),
                               last_training_label=int(t[train].max()),prior=prior,durations=stats)
        for k,p in pp.items():
            all_preds[k].append(p)
        all_t.append(t[score]);all_y.append(y[score]);all_prior.append(np.full(score.sum(),prior))
    t,y,pri=map(np.concatenate,(all_t,all_y,all_prior))
    assert np.all(t[:-1]<t[1:])
    pp={k:np.concatenate(p) for k,p in all_preds.items()}
    pooled=summary(t,y,pri,pp)
    years={name:int(sum(f["scores"]["cut"]["ba"]>f["scores"][name]["ba"]
                       for f in folds.values())) for name in BASE}
    pooled["diagnostic"]=dict(years_positive=years,passes=bool(
        all(pooled["lower_corrected"]["cut_vs_"+name]>0 for name in BASE)
        and min(years["fixed"],years["hashed"])>=4))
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

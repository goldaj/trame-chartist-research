"""BATHY: relative occupied price levels and volume attribution"""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.s3r_exotic.dr8 import H1,SOURCE,read,files,cohort,month,confusion,ba
from research.s3r_exotic.orbit import fields,ridge
from research.s3r_exotic.tide import clock

PROTOCOL="120c9e89742453d020c92bae672dd3166960b025"
BASE=("hour","time","rolled")
WIDTHS=(16,64,256)


def masses(prices,volumes):
    w=volumes.shape[1]
    sigma=np.maximum(.25,1e4*np.median(np.abs(np.diff(prices,axis=1)),axis=1))*np.sqrt(w)
    r=1e4*(prices[:,:-1]-prices[:,-1:])/sigma[:,None]
    bins=np.searchsorted(np.array([-2.,-1.,-.5,.5,1.,2.]),r,side="right")
    total=volumes.sum(1)
    rolled=np.roll(volumes,w//2,axis=1)
    z=[[],[],[]]
    for b in range(7):
        a=bins==b
        z[0].append(a.mean(1))
        z[1].append((a*volumes).sum(1)/np.where(total>0,total,1.))
        z[2].append((a*rolled).sum(1)/np.where(total>0,total,1.))
    return tuple(np.column_stack(v) for v in z)


def grammar(ts,lp,vol,i):
    data=[[],[],[],[]]
    for w in WIDTHS:
        blocks=[[],[],[],[]]
        offsets=np.arange(-w,1,dtype=np.int64)
        for start in range(0,len(i),2048):
            k=i[start:start+2048]
            p=np.maximum(0,k[:,None]+offsets)
            weights=vol[p[:,:-1]]
            valid=np.all(ts[p]==ts[k,None]+H1*offsets,axis=1)&(weights>=0).all(1)&(weights.sum(1)>0)
            for out,v in zip(blocks,masses(lp[p],weights)):
                out.append(np.where(valid[:,None],v,0.))
            blocks[-1].append(valid[:,None])
        for z,buf in zip(data,blocks):
            z.append(np.vstack(buf))
    return tuple(np.column_stack(v) for v in data)


def check():
    q=np.array([[0.,.04,.08,.04,.05]])
    v=np.array([[1.,2.,3.,100.]])
    t,a,b=masses(q,v)
    for x in (t,a,b):
        np.testing.assert_allclose(x.sum(1),1.)
    assert not np.array_equal(a,b)
    for x,z in zip((t,a,b),masses(q,1000*np.roll(v,2,axis=1))):
        assert np.isclose(x.sum(1),z.sum(1))
    hrs=np.arange(601)*H1
    price=np.exp(np.random.default_rng(16).normal(5,.1,len(hrs)))
    vols=np.random.default_rng(16).uniform(1,100,len(hrs))
    a=grammar(hrs,np.log(price),vols,np.array([599]))
    b=grammar(hrs,np.log(3000*price),99*vols,np.array([599]))
    for x,z in zip(a,b):
        np.testing.assert_allclose(x,z,atol=1e-14)
    price[-1]*=18.
    b=grammar(hrs,np.log(price),vols,np.array([599]))
    for x,z in zip(a,b):
        np.testing.assert_allclose(x,z,atol=0.)
    hrs[400:]+=H1
    v=grammar(hrs,np.log(price),vols,np.array([599]))
    np.testing.assert_array_equal(v[-1],[[1,1,0]])
    assert not any(x[:,14:].any() for x in v[:-1])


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
    comparisons=[("bathy",b) for b in BASE]
    delta={a+"_vs_"+b:np.quantile(boot[a]-boot[b],[.025,.975]).tolist() for a,b in comparisons}
    corrected={a+"_vs_"+b:float(np.quantile(boot[a]-boot[b],.05/len(BASE))) for a,b in comparisons if b in BASE}
    return dict(scores=score,attribution_delta_ci95=delta,lower_corrected=corrected,n=len(y),months=len(months))



def run(folder,out):
    check()
    assert sha256(files(folder,"H1")[0].read_bytes()).hexdigest()==SOURCE
    ts,price,vol=read("H1",folder)
    j,k,has=cohort(ts,price,vol)
    i=j[has]
    lp=np.log(price)
    x=1e4*np.diff(lp[i[:,None]+np.arange(-20,1)],axis=1)
    t=ts[i]+2*H1
    y=price[k[has]]>price[i]
    assert len(y)==78299
    hour=np.c_[fields(x,4),clock(t-H1)[:,:4]]
    time,actual,rotated,mask=grammar(ts,lp,vol,i)
    features={"hour":hour,"bathy":np.c_[hour,time,actual,mask],"rolled":np.c_[hour,time,rotated,mask],
              "frugal":np.c_[hour,time[:,:7],actual[:,:7],mask[:,:1]],"time":np.c_[hour,time,mask]}
    all_preds={k:[] for k in ("constant",*features)}
    all_t,all_y,all_prior=[],[],[]
    folds={}
    for year in range(2017,2022):
        a,b=[int(np.datetime64(str(v),"s").astype(int)) for v in (year,year+1)]
        train=t<a-20*H1
        score=(t>=a)&(t<b)
        assert not (train&score).any() and t[train].max()+20*H1<t[score].min()
        prior=float(y[train].mean())
        pp={"constant":np.full(score.sum(),prior)}
        for name,f in features.items():
            pp[name]=ridge(f[train],f[score],y[train])
        folds[str(year)]=summary(t[score],y[score],prior,pp)
        folds[str(year)].update(train_n=int(train.sum()),last_training_label=int(t[train].max()),prior=prior,
                               valid_width_counts=mask[score].sum(0).astype(int).tolist())
        for k,p in pp.items():
            all_preds[k].append(p)
        all_t.append(t[score]);all_y.append(y[score]);all_prior.append(np.full(score.sum(),prior))
    t,y,pri=map(np.concatenate,(all_t,all_y,all_prior))
    assert np.all(t[:-1]<t[1:])
    pp={k:np.concatenate(p) for k,p in all_preds.items()}
    pooled=summary(t,y,pri,pp)
    years={name:int(sum(f["scores"]["bathy"]["ba"]>f["scores"][name]["ba"]
                       for f in folds.values())) for name in BASE}
    pooled["diagnostic"]=dict(years_positive=years,passes=bool(
        all(pooled["lower_corrected"]["bathy_vs_"+name]>0 for name in BASE)
        and years["rolled"]>=4))
    proof=dict(t=t,y=y,prior=pri,**pp)
    h=sha256()
    for k,v in proof.items():
        h.update(k.encode())
        h.update(v.tobytes())
    manifest=dict(folds=folds,pooled=pooled,protocol=PROTOCOL,source_sha256=SOURCE,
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
    args=p.parse_args()
    run(args.data,args.out)

"""MOORING: anchored market phases and causal persistence"""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.s3r_exotic.dr8 import H1,SOURCE,read,files,cohort,month,confusion,ba
from research.s3r_exotic.orbit import fields,ridge
from research.s3r_exotic.tide import clock

PROTOCOL="ec3074e7bb3b128853db244dc298a927186c33df"
BASE=("hour","frugal","reversed")
WIDTHS=(4,16,64,256)


def state(s):
    end=s[:,-1]
    matches=(s==end[:,None])[:,::-1]
    age=np.cumprod(matches,axis=1).sum(1)/s.shape[1]
    return np.c_[end,s.mean(1),(s[:,:-1]!=s[:,1:]).mean(1),end*age]


def grammar(ts,lp,i):
    data=[]
    foil=[]
    for w in WIDTHS:
        blocks=[]
        controls=[]
        offsets=np.arange(-2*w+1,1,dtype=np.int64)
        for start in range(0,len(i),2048):
            k=i[start:start+2048]
            p=np.maximum(0,k[:,None]+offsets)
            valid=np.all(ts[p]==ts[k,None]+H1*offsets,axis=1)
            prices=lp[p]
            level=np.median(prices[:,:w],axis=1)
            s=np.sign(prices[:,w:]-level[:,None])
            z=np.c_[s[:,:-1][:,::-1],s[:,-1]]
            blocks.append(np.c_[np.where(valid[:,None],state(s),0.),valid])
            controls.append(np.c_[np.where(valid[:,None],state(z),0.),valid])
        data.append(np.vstack(blocks))
        foil.append(np.vstack(controls))
    return np.column_stack(data),np.column_stack(foil)


def check():
    fixture=np.array([[1.,-1.,1.,1.]])
    z=np.c_[fixture[:,:-1][:,::-1],fixture[:,-1]]
    np.testing.assert_array_equal(state(fixture)[:,:2],state(z)[:,:2])
    s=np.array([[-1.,1.,1.,1.]])
    z=np.c_[s[:,:-1][:,::-1],s[:,-1]]
    assert state(s)[0,3]==.75 and state(z)[0,3]==.25
    t=np.arange(601)*H1
    price=np.exp(np.random.default_rng(16).normal(5,.1,len(t)))
    a=grammar(t,np.log(price),np.array([599]))
    np.testing.assert_array_equal(a,grammar(t,np.log(3000*price),np.array([599])))
    price[-1]*=18.
    np.testing.assert_array_equal(a,grammar(t,np.log(price),np.array([599])))
    t[300:]+=H1
    z,_=grammar(t,np.log(price),np.array([599]))
    np.testing.assert_array_equal(z[:,[4,9,14,19]],[[1,1,1,0]])
    assert not z[:,15:].any()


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
    comparisons=[("mooring",b) for b in BASE]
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
    phase,rev=grammar(ts,lp,i)
    features={"hour":hour,"mooring":np.c_[hour,phase],"reversed":np.c_[hour,rev],
              "frugal":np.c_[hour,phase[:,:5]],"long":np.c_[hour,phase[:,10:]]}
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
                               valid_width_counts=phase[score,4::5].sum(0).astype(int).tolist())
        for k,p in pp.items():
            all_preds[k].append(p)
        all_t.append(t[score]);all_y.append(y[score]);all_prior.append(np.full(score.sum(),prior))
    t,y,pri=map(np.concatenate,(all_t,all_y,all_prior))
    assert np.all(t[:-1]<t[1:])
    pp={k:np.concatenate(p) for k,p in all_preds.items()}
    pooled=summary(t,y,pri,pp)
    years={name:int(sum(f["scores"]["mooring"]["ba"]>f["scores"][name]["ba"]
                       for f in folds.values())) for name in BASE}
    pooled["diagnostic"]=dict(years_positive=years,passes=bool(
        all(pooled["lower_corrected"]["mooring_vs_"+name]>0 for name in BASE)
        and years["reversed"]>=4))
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

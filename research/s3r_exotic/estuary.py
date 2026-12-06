"""ESTUARY: causal distribution transport between consecutive hourly blocks."""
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

PROTOCOL="20e61b74c0914c59c614aa88e6454d1cd8f5d787"
BASE=("cut","common","interleaved","shuffled")
WIDTHS=(12,24,72)


def transport(old,new,scale):
    delta=np.quantile(new,[.1,.25,.5,.75,.9],axis=1)-np.quantile(old,[.1,.25,.5,.75,.9],axis=1)
    loc=delta[2]
    return np.tanh(np.c_[loc,(delta[[0,1,3,4]]-loc).T]/scale[:,None])


def references(ts,close,i):
    data={name:[] for name in ("estuary","interleaved","shuffled")}
    commons=[]
    for w in WIDTHS:
        lag=np.arange(2*w,-1,-1)
        p=np.maximum(i[:,None]-lag,0)
        good=np.all(ts[p]==ts[i,None]-lag*H1,axis=1)
        history=close[p]
        rr=1e4*np.log(history[:,1:]/history[:,:-1])
        scale=np.maximum(.25,np.median(np.abs(rr),axis=1))
        lo,med,hi=np.quantile(rr,[.25,.5,.75],axis=1)
        commons.append(np.c_[np.where(good[:,None],np.tanh(np.c_[med,hi-lo]/scale[:,None]),0.),good])
        rnd=np.random.default_rng(20261206+w).permutation(2*w)
        for name,a,b in (("estuary",rr[:,:w],rr[:,w:]),("interleaved",rr[:,::2],rr[:,1::2]),
                          ("shuffled",rr[:,rnd[:w]],rr[:,rnd[w:]])):
            data[name].append(np.where(good[:,None],transport(a,b,scale),0.))
    common=np.column_stack(commons)
    small=np.column_stack([v[:,0] for v in data["estuary"]])
    return {"common":common,"small":np.c_[common,small],
            **{name:np.column_stack([common,*z]) for name,z in data.items()}}


def check():
    check_cushion()
    a=np.arange(12.)[None,:]
    np.testing.assert_allclose(transport(a,a+5,np.array([2.])),[[np.tanh(2.5),0,0,0,0]],atol=1e-14)
    b=a*2-5.5
    q=transport(a,b,np.array([2.]))
    assert q[0,0]==0 and q[0,1]<0 and q[0,-1]>0
    rr=np.arange(24)
    p=np.random.default_rng(20261218).permutation(24)
    np.testing.assert_array_equal(np.sort(np.r_[rr[p[:12]],rr[p[12:]]]),rr)
    ts=np.arange(150)*H1; price=100+np.sin(np.arange(150)*.32); i=np.array([148])
    q=references(ts,price,i)
    assert np.all(q["common"][0,2::3]==1)
    z=references(ts,price*3000,i)
    for k in q:
        np.testing.assert_allclose(q[k],z[k],atol=1e-12)
    price[-1]*=43
    z=references(ts,price,i)
    for k in q:
        np.testing.assert_array_equal(q[k],z[k])
    keep=np.arange(150)!=140
    z=references(ts[keep],price[keep],i-1)
    assert not any(v.any() for v in z.values())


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
    comparisons=[("estuary",b) for b in (*BASE,"hour","whole","small")]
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
    zs=references(ts,price,j[has])
    root=np.c_[base,cc]
    inputs={"hour":hour,"whole":base,"cut":root,
            **{name:np.c_[root,v] for name,v in zs.items()}}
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
        folds[str(year)].update(train_n=int(train.sum()),joined=int(usable[score].sum()),last_training_label=int(t[train].max()),prior=prior,
                               history_joined=zs["common"][score,2::3].sum(0).astype(int).tolist())
        for k,p in pp.items():
            all_preds[k].append(p)
        all_t.append(t[score]);all_y.append(y[score]);all_prior.append(np.full(score.sum(),prior))
    t,y,pri=map(np.concatenate,(all_t,all_y,all_prior))
    assert np.all(t[:-1]<t[1:])
    pp={k:np.concatenate(p) for k,p in all_preds.items()}
    pooled=summary(t,y,pri,pp)
    years={name:int(sum(f["scores"]["estuary"]["ba"]>f["scores"][name]["ba"]
                       for f in folds.values())) for name in BASE}
    pooled["diagnostic"]=dict(years_positive=years,passes=bool(
        all(pooled["lower_corrected"]["estuary_vs_"+name]>0 for name in BASE)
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

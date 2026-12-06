"""RETURN: re-entries into price bands in already closed historical hours."""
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

from research.s3r_exotic.cairn import references as density

PROTOCOL="f41389b10d8673257b863d627b123c8ac1ae5398"
BASE=("cut","density","reverse","shuffled")
WIDTHS=(24,72)


def reentry(d,radius):
    w=d.shape[1]
    near=np.abs(d)<=radius
    hit=~near[:,:-1]&near[:,1:]
    return np.c_[hit.sum(1),(hit*np.sign(d[:,:-1])).sum(1),
                 np.max(np.where(hit,np.arange(1,w),0),axis=1)]/(w-1)


def references(ts,close,i):
    data={name:[] for name in ("return","reverse","shuffled")}
    for w in WIDTHS:
        indices=i[:,None]-np.arange(w,0,-1)
        p=np.maximum(indices,0)
        complete=np.all(ts[p]==ts[i,None]-np.arange(w,0,-1)*H1,axis=1)
        history=close[p]
        scale=np.maximum(.25,np.median(np.abs(1e4*np.log(history[:,1:]/history[:,:-1])),axis=1))
        d=1e4*np.log(history/close[i,None])/scale[:,None]
        perm=np.r_[0,np.random.default_rng(20261206+w).permutation(np.arange(1,w-1)),w-1]
        for name,path in (("return",d),("reverse",np.c_[d[:,0],d[:,1:-1][:,::-1],d[:,-1]]),
                          ("shuffled",d[:,perm])):
            data[name].extend(np.where(complete[:,None],reentry(path,r),0.) for r in (2.,8.))
    return {"small":data["return"][0],**{name:np.column_stack(v) for name,v in data.items()}}


def check():
    check_cushion()
    a=np.array([[4.,0.,5.,1.,-5.,0.]])
    b=np.array([[4.,5.,-5.,0.,1.,0.]])
    assert np.array_equal(np.sort(a),np.sort(b))
    np.testing.assert_array_equal(a[:,[0,-1]],b[:,[0,-1]])
    np.testing.assert_allclose(reentry(a,2.),[[3/5,1/5,1.]])
    np.testing.assert_allclose(reentry(b,2.),[[1/5,-1/5,3/5]])
    np.testing.assert_array_equal(reentry(np.ones((1,6))*3,2.),0.)
    ts=np.arange(82)*H1; p=100+np.sin(np.arange(82)*.32); i=np.array([80])
    q=references(ts,p,i)
    assert q["return"].any()
    z=references(ts,p*3000,i)
    for k in q:
        np.testing.assert_array_equal(q[k],z[k])
    p[-1]*=43
    z=references(ts,p,i)
    for k in q:
        np.testing.assert_array_equal(q[k],z[k])
    keep=np.arange(82)!=70
    z=references(ts[keep],p[keep],i-1)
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
    comparisons=[("return",b) for b in (*BASE,"hour","whole","small")]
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
    i=j[has]
    zs=references(ts,price,i)
    original=density(ts,price,vol,i)
    root=np.c_[base,cc]
    common=np.c_[root,original["cairn"]]
    inputs={"hour":hour,"whole":base,"cut":root,"density":common,
            **{name:np.c_[common,v] for name,v in zs.items()}}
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
                               history_joined=original["rank"][score,1::2].sum(0).astype(int).tolist())
        for k,p in pp.items():
            all_preds[k].append(p)
        all_t.append(t[score]);all_y.append(y[score]);all_prior.append(np.full(score.sum(),prior))
    t,y,pri=map(np.concatenate,(all_t,all_y,all_prior))
    assert np.all(t[:-1]<t[1:])
    pp={k:np.concatenate(p) for k,p in all_preds.items()}
    pooled=summary(t,y,pri,pp)
    years={name:int(sum(f["scores"]["return"]["ba"]>f["scores"][name]["ba"]
                       for f in folds.values())) for name in BASE}
    pooled["diagnostic"]=dict(years_positive=years,passes=bool(
        all(pooled["lower_corrected"]["return_vs_"+name]>0 for name in BASE)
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

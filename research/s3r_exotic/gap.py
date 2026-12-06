"""GAP: inter-hour native gaps and range-based filling."""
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
from research.s3r_exotic.terrace import ranges
import csv
import gzip
from datetime import datetime

PROTOCOL="3710ddb55837d9a94c7c5b238016fca1ef181abe"
BASE=("cut","permuted","reflected")


def openings(folder,t):
    stamp=[]; out=[]
    for path in files(folder,"H1"):
        with gzip.open(path,"rt",encoding="utf-8",newline="") as stream:
            rdr=csv.reader(stream)
            assert next(rdr)[:6]==["datetime_utc","open","high","low","close","volume"]
            for row in rdr:
                if row[0][:4]>="2022":
                    break
                stamp.append(int(datetime.fromisoformat(row[0]).timestamp()))
                out.append(float(row[1]))
    np.testing.assert_array_equal(t,stamp)
    return np.array(out)


def bits(r,g,touch):
    s=(np.abs(g)+np.abs(r-g)).sum(1)
    return np.c_[g.sum(1)/np.where(s>0,s,1.),(g==0).mean(1),(np.sign(g)*~touch).mean(1)]


def features(t,p,o,l,h,i,w):
    ts=t[i,None]-H1*np.arange(w,-1,-1)
    j=np.minimum(np.searchsorted(t,ts),len(t)-1)
    ok=np.all(t[j]==ts,axis=1)
    old=p[j[:,:-1]]; c=p[j[:,1:]]; op=o[j[:,1:]]
    lo=l[j[:,1:]]; hi=h[j[:,1:]]
    valid=np.isfinite(old)&np.isfinite(c)&np.isfinite(op)&np.isfinite(lo)&np.isfinite(hi)
    ok&=(valid&(old>0)&(lo>0)&(lo<=np.minimum(c,op))&(hi>=np.maximum(c,op))).all(1)
    aa,bb,cc=[np.where(ok[:,None],v,1.) for v in (old,c,op)]
    ret=np.log(bb/aa); gap=np.log(cc/aa)
    touch=(lo<=old)&(old<=hi)
    perm=np.random.default_rng(20261206).permutation(w)
    return {k:np.where(ok[:,None],bits(ret,v,touch),0.) for k,v in
            {"gap":gap,"permuted":gap[:,perm],"reflected":-gap}.items()},ok


def references(t,p,o,l,h,i):
    (a,c),(b,d),(e,f)=[features(t,p,o,l,h,i,w) for w in (4,24,72)]
    out={k:np.c_[a[k],b[k],c,d] for k in a}
    out.update(small=np.c_[a["gap"],c],rich=np.c_[a["gap"],b["gap"],e["gap"],c,d,f])
    return out


def check():
    check_cushion()
    g=np.array([[0.,2.,-1.]])
    r=np.array([[0.,2.,0.]])
    np.testing.assert_allclose(bits(r,g,np.array([[True,False,True]])),[[.25,1./3,1./3]])
    t=np.arange(82)*H1
    p=np.arange(82,dtype=float)+10
    o=p-.2;l=o-.15;h=p+.35
    i=np.array([78])
    a=references(t,p,o,l,h,i)
    for k,b in references(t,p*7,o*7,l*7,h*7,i).items():
        np.testing.assert_allclose(a[k],b,atol=1e-12)
    l[79:]*=30.
    for k,b in references(t,p,o,l,h,i).items():
        np.testing.assert_array_equal(a[k],b)
    keep=np.arange(82)!=76
    assert all(not x.any() for x in references(t[keep],p[keep],o[keep],l[keep],h[keep],np.array([77])).values())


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
    comparisons=[("gap",b) for b in (*BASE,"hour","whole","small","rich")]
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
    lo,hi=ranges(folder,ts)
    op=openings(folder,ts)
    zs=references(ts,price,op,lo,hi,j[has])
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
        folds[str(year)].update(train_n=int(train.sum()),joined=int(usable[score].sum()),last_training_label=int(t[train].max()),prior=prior,valid=int(zs["gap"][score,-1].sum()))
        for k,p in pp.items():
            all_preds[k].append(p)
        all_t.append(t[score]);all_y.append(y[score]);all_prior.append(np.full(score.sum(),prior))
    t,y,pri=map(np.concatenate,(all_t,all_y,all_prior))
    assert np.all(t[:-1]<t[1:])
    pp={k:np.concatenate(p) for k,p in all_preds.items()}
    pooled=summary(t,y,pri,pp)
    years={name:int(sum(f["scores"]["gap"]["ba"]>f["scores"][name]["ba"]
                       for f in folds.values())) for name in BASE}
    pooled["diagnostic"]=dict(years_positive=years,passes=bool(
        all(pooled["lower_corrected"]["gap_vs_"+name]>0 for name in BASE)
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

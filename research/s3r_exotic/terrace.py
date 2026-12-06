"""TERRACE: fractional occupancy of previously closed hourly bar ranges."""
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

import csv
from datetime import datetime
import gzip

PROTOCOL="1138544c0fd64c2a7b2e49bc61bcbbb0b62e0a03"
BASE=("cut","density","symmetry","mirror")
WIDTHS=(24,72)


def ranges(folder,ts):
    stamps=[]; highs=[]; lows=[]
    for p in files(folder,"H1"):
        with gzip.open(p,"rt",encoding="utf-8",newline="") as stream:
            rdr=csv.reader(stream)
            assert next(rdr)[:6]==["datetime_utc","open","high","low","close","volume"]
            for row in rdr:
                if row[0][:4]>="2022":
                    break
                stamps.append(int(datetime.fromisoformat(row[0]).timestamp()))
                highs.append(float(row[2]))
                lows.append(float(row[3]))
    np.testing.assert_array_equal(stamps,ts)
    return np.array(lows),np.array(highs)


def overlap(lo,hi,w,radius):
    span=hi-lo
    s=np.where(span>0,span,1.)
    pos=np.maximum(0.,np.minimum(hi,radius)-np.maximum(lo,0.))
    neg=np.maximum(0.,np.minimum(hi,0.)-np.maximum(lo,-radius))
    point=np.abs(lo)<=radius
    mass=np.where(span>0,(pos+neg)/s,point)
    signed=np.where(span>0,(pos-neg)/s,point*np.sign(lo))
    total=w.sum(1,keepdims=True)
    wt=np.where(total>0,w/np.where(total>0,total,1.),1./w.shape[1])
    return np.c_[(mass*wt).sum(1),(signed*wt).sum(1)]


def references(ts,close,vol,low,high,i):
    data={name:[] for name in ("terrace","symmetry","mirror")}
    small=None
    for w in WIDTHS:
        indices=i[:,None]-np.arange(w,0,-1)
        p=np.maximum(indices,0)
        complete=np.all(ts[p]==ts[i,None]-np.arange(w,0,-1)*H1,axis=1)
        history=close[p]
        l,h=low[p],high[p]
        valid=np.isfinite(l)&np.isfinite(h)&(l>0)&(l<=history)&(h>=history)
        good=complete&valid.all(1)
        scale=np.maximum(.25,np.median(np.abs(1e4*np.log(history[:,1:]/history[:,:-1])),axis=1))
        c=1e4*np.log(history/close[i,None])/scale[:,None]
        lo=1e4*np.log(np.where(valid,l,history)/close[i,None])/scale[:,None]
        hi=1e4*np.log(np.where(valid,h,history)/close[i,None])/scale[:,None]
        half=.5*(hi-lo)
        for name,a,b in (("terrace",lo,hi),("symmetry",c-half,c+half),("mirror",2*c-hi,2*c-lo)):
            q=[np.where(good[:,None],overlap(a,b,vol[p],r),0.) for r in (2.,8.)]
            data[name].append(np.c_[*q,good])
            if w==24 and name=="terrace":
                small=np.c_[q[0],good]
    return {"small":small,**{name:np.column_stack(z) for name,z in data.items()}}


def check():
    check_cushion()
    a=np.array([[-3.,0.,1.,0.]])
    b=np.array([[1.,0.,1.,3.]])
    np.testing.assert_allclose(overlap(a,b,np.ones_like(a),2.),[[41/48,17/48]])
    ts=np.arange(82)*H1; p=100+np.sin(np.arange(82)*.32); i=np.array([80])
    lo=p-.3; hi=p+.8; vol=3+np.cos(np.arange(82)*.6)
    q=references(ts,p,vol,lo,hi,i)
    assert q["terrace"][0,4]==1 and q["terrace"][0,9]==1
    z=references(ts,p*3000,vol*20,lo*3000,hi*3000,i)
    for k in q:
        np.testing.assert_allclose(q[k],z[k],atol=1e-12)
    p[-1]*=43; lo[-1]*=40; hi[-1]*=40
    z=references(ts,p,vol,lo,hi,i)
    for k in q:
        np.testing.assert_array_equal(q[k],z[k])
    keep=np.arange(82)!=70
    z=references(ts[keep],p[keep],vol[keep],lo[keep],hi[keep],i-1)
    assert not any(v.any() for v in z.values())
    lo[70]=p[70]+1.
    z=references(ts,p,vol,lo,hi,i)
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
    comparisons=[("terrace",b) for b in (*BASE,"hour","whole","small")]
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
    lows,highs=ranges(folder,ts)
    zs=references(ts,price,vol,lows,highs,i)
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
                               history_joined=zs["terrace"][score,4::5].sum(0).astype(int).tolist())
        for k,p in pp.items():
            all_preds[k].append(p)
        all_t.append(t[score]);all_y.append(y[score]);all_prior.append(np.full(score.sum(),prior))
    t,y,pri=map(np.concatenate,(all_t,all_y,all_prior))
    assert np.all(t[:-1]<t[1:])
    pp={k:np.concatenate(p) for k,p in all_preds.items()}
    pooled=summary(t,y,pri,pp)
    years={name:int(sum(f["scores"]["terrace"]["ba"]>f["scores"][name]["ba"]
                       for f in folds.values())) for name in BASE}
    pooled["diagnostic"]=dict(years_positive=years,passes=bool(
        all(pooled["lower_corrected"]["terrace_vs_"+name]>0 for name in BASE)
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

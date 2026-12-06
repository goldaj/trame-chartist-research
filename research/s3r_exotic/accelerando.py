"""ACCELERANDO: time changes between same-sign impulses."""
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



from research.s3r_exotic.reckon import record

PROTOCOL="71309dced01f3c531bb75fc08ab7c4fa8a9da808"
BASE=("cut","uniform","rotation")


def glyph(r):
    med=np.median(np.abs(r),axis=1,keepdims=True)
    age=np.arange(r.shape[1])
    out=[];control=[]
    for hit in (r>med,-r>med):
        n=hit.sum(1)
        ix=np.sort(np.where(hit,age,-1),axis=1)
        a,b,c=ix[:,-1],ix[:,-2],ix[:,-3]
        first=ix[np.arange(len(ix)),np.minimum(r.shape[1]-1,r.shape[1]-n)]
        last=np.maximum(0,a-b)
        prev=np.maximum(0,b-c)
        avg=np.maximum(0,b-first)/np.maximum(1,n-2)
        out.extend((np.where(n>=3,(prev-last)/np.maximum(1,prev+last),0.),np.where(n>=3,(avg-last)/np.maximum(1,avg+last),0.)))
        control.extend((n/r.shape[1],np.where(n>=2,(a-first)/np.maximum(1,n-1)/r.shape[1],0.)))
    return np.column_stack(out),np.column_stack(control)


def references(ts,close,i,mt,mp,mv):
    times=ts[i,None]+60*np.arange(60)
    pos=np.minimum(np.searchsorted(mt,times),len(mt)-1)
    p=mp[pos]
    mask=np.all(mt[pos]==times,axis=1)&(np.abs(1e4*np.log(p[:,-1]/close[i]))<=1.)
    r=np.round(1e4*np.log(p[:,1:]/p[:,:-1]),8)
    f,u=glyph(r)
    q=glyph(r[:,(7*np.arange(59))%59])[0]
    return {k:np.c_[np.where(mask[:,None],val,0.),mask] for k,val in
            (("accelerando",f),("rotation",q),("uniform",u))}


def check():
    check_cushion()
    r=np.zeros((2,12))
    r[0,[1,7,9]]=2.;r[1,[1,3,9]]=2.
    f,u=glyph(r)
    np.testing.assert_array_equal(u[0],u[1])
    np.testing.assert_array_equal(f[:,0],[.5,-.5])
    mt=np.arange(61)*60; ts=np.array([0])
    p=100+np.sin((np.arange(61)//3)*.3)
    v=3+np.cos(np.arange(61)*.7)
    a=references(ts,p[[59]],np.array([0]),mt,p,v)
    assert a["accelerando"][0,-1]==1
    b=references(ts,p[[59]]*3000,np.array([0]),mt,p*3000,v*20)
    for k in a:
        np.testing.assert_allclose(a[k],b[k],atol=1e-10)
    p[-1]*=43; v[-1]*=5
    b=references(ts,p[[59]],np.array([0]),mt,p,v)
    for k in a:
        np.testing.assert_array_equal(a[k],b[k])
    keep=np.arange(61)!=13
    b=references(ts,p[[59]],np.array([0]),mt[keep],p[keep],v[keep])
    assert not any(v.any() for v in b.values())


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
    comparisons=[("accelerando",b) for b in (*BASE,"hour","whole")]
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
    root=np.c_[base,cc]
    zs=references(ts,price,j[has],mt,mp,mv)
    inputs={"hour":hour,"whole":base,"cut":root,**{name:np.c_[root,f] for name,f in zs.items()}}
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
    frozen,_=record(Path("."),54)
    for k,v in (("t",t),("y",y),("prior",pri),("cut",pp["cut"])):
        np.testing.assert_array_equal(v,frozen[k])
    pooled=summary(t,y,pri,pp)
    pooled["flips"]={k:int(np.count_nonzero((v>pri)!=(pp["cut"]>pri))) for k,v in pp.items()}
    pooled["eligible"]=int(zs["accelerando"][-len(t):,-1].sum())
    years={name:int(sum(f["scores"]["accelerando"]["ba"]>f["scores"][name]["ba"]
                       for f in folds.values())) for name in BASE}
    pooled["diagnostic"]=dict(years_positive=years,passes=bool(
        all(pooled["lower_corrected"]["accelerando_vs_"+name]>0 for name in BASE)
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

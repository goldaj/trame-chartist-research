"""CUSHION: realized recovery and avoidance of temporal hindsight"""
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

PROTOCOL="9d6f125c7995d961c79781db6a0269a6bb61f456"
BASE=("whole","reverse","shock")


def blocks(r):
    n,w=r.shape
    j=w-4-np.argmax(np.abs(r[:,:w-3][:,::-1]),axis=1)
    age=w-1-j
    row=np.arange(n)
    v=r[row,j]
    ii=np.arange(w)[None,:]
    u=np.where(ii<age[:,None],r[row[:,None],np.minimum(w-1,j[:,None]+1+ii)],0.)
    rv=np.where(ii<age[:,None],r[:,::-1],0.)
    d=np.maximum(.25,np.abs(r).sum(1))
    first=v/d
    length=age/w
    total=u.sum(1)/d
    sign=np.sign(v)
    def two(q):
        mn=np.minimum(0.,np.cumsum(q*sign[:,None],axis=1).min(1))
        return q[:,:3].sum(1)/d,sign*mn/d
    s,e=two(u)
    sr,er=two(rv)
    expressions=(np.c_[first,length,total,s,e],np.c_[first,length,total,sr,er],
                 np.c_[first,length,first,length,first])
    return tuple(np.where((v!=0)[:,None],z,0.) for z in expressions)


def encode(r):
    data=[blocks(r[:,-w:]) for w in (10,20,40)]
    return [np.column_stack(z) for z in zip(*data)]


def describe(ts,close,mt,mp):
    times=ts[:,None]+60*np.arange(60)
    pos=np.minimum(np.searchsorted(mt,times),len(mt)-1)
    mask=np.all(mt[pos]==times,axis=1)&(np.abs(1e4*np.log(mp[pos[:,-1]]/close))<=1.)
    cr=mp[pos]
    r=1e4*np.log(cr[:,1:]/cr[:,:-1])
    return {k:np.c_[np.where(mask[:,None],v,0.),mask]
            for k,v in zip(("cushion","reverse","shock"),encode(r))},mask


def check():
    check_rift()
    q=np.array([[0.,5.,0.,5.,-3.,-4.,1.,1.,2.,0.]])
    z=blocks(q)
    np.testing.assert_array_equal(z[0][:,:3],z[1][:,:3])
    assert z[0][0,1]==.6 and z[0][0,4]<z[1][0,4]
    for a,b in zip(z,blocks(-q)):
        np.testing.assert_array_equal(a*np.array([-1,1,-1,-1,-1]) if not np.array_equal(a,z[2])
                                      else a*np.array([-1,1,-1,1,-1]),b)
    assert not any(v.any() for v in blocks(q*0))
    t=np.arange(61)*60; p=100+np.random.default_rng(16).uniform(0,1,61)
    v,m=describe(np.array([0]),p[59:60],t,p)
    p[-1]*=43
    z,_=describe(np.array([0]),p[59:60],t,p)
    for k in v:
        np.testing.assert_array_equal(v[k],z[k])
    miss=np.arange(61)!=13
    z,n=describe(np.array([0]),p[59:60],t[miss],p[miss])
    assert m[0] and not n[0] and all(not x.any() for x in z.values())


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
    comparisons=[("cushion",b) for b in (*BASE,"hour","cushion_only")]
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
    inputs={"hour":hour,"whole":base,"cushion_only":np.c_[hour,features["cushion"]],
            **{name:np.c_[base,v] for name,v in features.items()}}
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
    years={name:int(sum(f["scores"]["cushion"]["ba"]>f["scores"][name]["ba"]
                       for f in folds.values())) for name in BASE}
    pooled["diagnostic"]=dict(years_positive=years,passes=bool(
        all(pooled["lower_corrected"]["cushion_vs_"+name]>0 for name in BASE)
        and years["reverse"]>=4))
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

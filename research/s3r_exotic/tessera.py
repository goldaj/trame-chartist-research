"""TESSERA: factorized grammar with explicit pair interactions."""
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

from research.s3r_exotic.cairn import references as historical

PROTOCOL="527f81882ba80f0918ce55f9c5d5d55b261f445e"
BASE=("cut","margins","permuted")
PAIRS=((0,1),(0,2),(1,2))


def letter(value,valid,limit):
    return np.where(valid,np.where(value < -limit,0,np.where(value > limit,2,1)),3)


def letters(pivot,compact,rank):
    return np.c_[letter(pivot[:,1],pivot[:,3]>0,1/6),
                 letter(compact[:,3],compact[:,9]>0,0.),
                 letter(rank[:,2],rank[:,3]>0,1/3)]


def counts(a):
    n=len(a)
    m=np.stack([(np.bincount(a[:,i],minlength=4)+1)/(n+4) for i in range(3)])
    j=[]
    for p,q in PAIRS:
        outer=m[p,:,None]*m[q,None,:]
        raw=np.bincount(a[:,p]*4+a[:,q],minlength=16).reshape(4,4)
        j.append((raw+16*outer)/(n+16)/outer)
    return m,np.stack(j)


def scores(a,y,z,perm=False):
    rng=np.random.default_rng(20261206)
    votes=[]
    for cls in (False,True):
        b=a[y==cls].copy()
        if perm:
            for i in range(3):
                b[:,i]=rng.permutation(b[:,i])
        m,j=counts(b)
        marg=np.log(m[np.arange(3)[None,:],z]).sum(1)
        pair=sum(np.log(j[k,z[:,p],z[:,q]]) for k,(p,q) in enumerate(PAIRS))
        votes.append((marg,pair))
    return tuple(v-u for u,v in zip(*votes))


def decode(base,offset):
    p=np.clip(base,1e-6,1-1e-6)
    return 1/(1+np.exp(-(np.log(p/(1-p))+offset/3)))


def check():
    check_cushion()
    a=np.tile(np.array([[0,0,1],[0,2,1],[2,0,1],[2,2,1]]),(2000,1))
    y=np.tile(np.array([False,True,True,False]),2000)
    z=a[:4]
    m,p=scores(a,y,z)
    q,r=scores(a,y,z,perm=True)
    np.testing.assert_array_equal(m,0.)
    np.testing.assert_array_equal(m,q)
    assert np.all(np.abs(r)<.5)
    np.testing.assert_array_equal(decode(np.full(4,.5),p)>.5,y[:4])
    assert np.isfinite(np.array(scores(a,y,np.full((1,3),3)))).all()
    np.testing.assert_array_equal(letter(np.array([-1/6,1/6,.25,.25,-.25]),[1,1,1,0,1],1/6),[1,1,2,3,0])
    mt=np.arange(61)*60; p=100+np.sin(np.arange(61)*.3)
    v,ok=pivot_describe(np.array([0]),p[[59]],mt,p)
    c,_=describe(np.array([0]),p[[59]],mt,p)
    ts=np.arange(82)*H1; h=100+np.sin(np.arange(82)*.32); vol=np.ones(82)
    rank=historical(ts,h,vol,np.array([80]))["rank"]
    tok=letters(v["whole"],compact(c["cushion"])["post"],rank)
    p[-1]*=43; h[-1]*=23
    v,ok=pivot_describe(np.array([0]),p[[59]],mt,p)
    c,_=describe(np.array([0]),p[[59]],mt,p)
    rank=historical(ts,h,vol,np.array([80]))["rank"]
    np.testing.assert_array_equal(tok,letters(v["whole"],compact(c["cushion"])["post"],rank))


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
    comparisons=[("tessera",b) for b in (*BASE,"hour","whole","pairs_only")]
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
    rank=historical(ts,price,vol,j[has])["rank"]
    token=letters(pv["whole"],cc,rank)
    root=np.c_[base,cc]
    inputs={"hour":hour,"whole":base,"cut":root}
    all_preds={k:[] for k in ("constant",*inputs,"tessera","margins","pairs_only","permuted")}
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
        marg,pair=scores(token[train],y[train],token[score])
        mm,shuffled=scores(token[train],y[train],token[score],perm=True)
        np.testing.assert_array_equal(marg,mm)
        pp.update(tessera=decode(pp["cut"],marg+pair),margins=decode(pp["cut"],marg),
                  pairs_only=decode(pp["cut"],pair),permuted=decode(pp["cut"],mm+shuffled))
        folds[str(year)]=summary(t[score],y[score],prior,pp)
        folds[str(year)].update(train_n=int(train.sum()),joined=int(usable[score].sum()),
                               last_training_label=int(t[train].max()),prior=prior,
                               token_observed_train=len(np.unique(token[train],axis=0)),
                               token_observed_score=len(np.unique(token[score],axis=0)))
        for k,p in pp.items():
            all_preds[k].append(p)
        all_t.append(t[score]);all_y.append(y[score]);all_prior.append(np.full(score.sum(),prior))
    t,y,pri=map(np.concatenate,(all_t,all_y,all_prior))
    assert np.all(t[:-1]<t[1:])
    pp={k:np.concatenate(p) for k,p in all_preds.items()}
    pooled=summary(t,y,pri,pp)
    years={name:int(sum(f["scores"]["tessera"]["ba"]>f["scores"][name]["ba"]
                       for f in folds.values())) for name in BASE}
    pooled["diagnostic"]=dict(years_positive=years,passes=bool(
        all(pooled["lower_corrected"]["tessera_vs_"+name]>0 for name in BASE)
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

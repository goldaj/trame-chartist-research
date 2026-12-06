"""POLYRHYTHM: signed H1 price accents around accelerating volume accents."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.s3r_exotic.dr8 import H1,SOURCE,read,files,month,confusion,ba
from research.s3r_exotic.orbit import ridge
from research.s3r_exotic import cut
from research.s3r_exotic.dr8 import cohort
from research.s3r_exotic.orbit import fields
from research.s3r_exotic.tide import clock
from research.s3r_exotic.ember import compact

PROTOCOL="9c5bdea99d7a2a5eda5b4655887830356a2b83cc"
CONTROLS=("ridge","shift","level")
CONTRASTS=tuple(("poly",k) for k in CONTROLS)


LAGS=(-2,-1,1,2)


def top(a):
    ix=np.argsort(-a,axis=1,kind="stable")[:,:5]
    q=np.zeros_like(a,dtype=bool)
    np.put_along_axis(q,ix,True,axis=1)
    return q&(a>0)


def decorate(s,beat):
    i=np.arange(2,14)
    d=np.stack([beat[:,i+k] for k in LAGS],axis=1)
    return (s[:,None,i]*d).sum(2)/5.,((s[:,None,i]!=0)&d).sum(2)


def features(r,v):
    a=top(np.abs(r))*np.sign(r)
    dv=np.diff(v,axis=1)
    den=v[:,1:]+v[:,:-1]
    change=np.divide(dv,den,where=den>0,out=np.zeros_like(dv))
    beat=top(np.round(change,10))
    c,n=decorate(a,beat)
    q,_=decorate(a,np.roll(beat,5,axis=1))
    # Divide by a positive window maximum before ordering levels; proportional unit
    # changes then preserve exact ties after the ranking tolerance.
    vm=v[:,1:].max(1,keepdims=True)
    rel=np.divide(v[:,1:],vm,where=vm>0,out=np.zeros_like(v[:,1:]))
    raw,_=decorate(a,top(np.round(rel,10)))
    return dict(poly=c,shift=q,level=raw),n


def check():
    cut.check()
    w=np.zeros((1,16))
    w[0,7]=9.
    v=np.ones((1,17))
    v[0,7]=9.
    a,b=features(w,v)
    u=np.roll(v,2,axis=1)
    c,d=features(w,u)
    assert a["poly"][0,1]==.2 and c["poly"][0,2]==.2
    np.testing.assert_array_equal(np.sort(v),np.sort(u))
    np.testing.assert_array_equal(features(w,np.zeros_like(v))[0]["poly"],0.)
    price=100.*np.exp(np.arange(26)/10.+.012*np.sin(np.arange(26)))
    j=np.array([20,21,22])
    vol=5+np.sin(np.arange(26))
    a,_=extract(price,vol,j)
    price[23:]*=41
    vol[23:]*=20
    b,_=extract(price*3,vol*9,j)
    for k in a:
        np.testing.assert_allclose(a[k],b[k],atol=2e-10)


def extract(p,v,j):
    q=p[j[:,None]+np.arange(-16,1)]
    returns=np.round(1e4*np.diff(np.log(q),axis=1),10)
    return features(returns,v[j[:,None]+np.arange(-16,1)])


def scores(y,p,prior):
    return dict(ba=float(ba(confusion(y,p,prior).sum(0))),brier=float(np.mean((p-y)**2)))


def run(folder,out,manifest):
    check()
    assert sha256(files(folder,"H1")[0].read_bytes()).hexdigest()==SOURCE
    minute_hashes=cut.validate_minute_sources(folder,manifest)
    ts,p,v=read("H1",folder)
    mt,mp,_=read("M1",folder)
    j,k,has=cohort(ts,p,v)
    j,k=j[has],k[has]
    when=ts[j]+2*H1
    y=p[k]>p[j]
    ret=1e4*np.diff(np.log(p[j[:,None]+np.arange(-20,1)]),axis=1)
    hour=np.c_[fields(ret,4),clock(when-H1)[:,:4]]
    pv,ok=cut.pivot_describe(ts[j],p[j],mt,mp)
    f,mask=cut.describe(ts[j],p[j],mt,mp)
    np.testing.assert_array_equal(ok,mask)
    x=np.c_[hour,pv["whole"],compact(f["cushion"])["post"]]
    extra,activity=extract(p,v,j)
    designs={k:np.c_[x,f] for k,f in extra.items()}
    yy,tt,threshold=[],[],[]
    preds={}
    folds={}
    for year in range(2017,2022):
        a,b=[int(np.datetime64(str(v),"s").astype(int)) for v in (year,year+1)]
        train=when<a-20*H1
        score=(when>=a)&(when<b)
        assert when[train].max()+20*H1<when[score].min() and when[score].max()<int(np.datetime64("2022","s").astype(int))
        prior=float(y[train].mean())
        pp={"ridge":ridge(x[train],x[score],y[train]),"hour":ridge(hour[train],hour[score],y[train])}
        pp.update({k:ridge(f[train],f[score],y[train]) for k,f in designs.items()})
        folds[str(year)]={"n":int(score.sum()),"train_n":int(train.sum()),"prior":prior,
            "scores":{k:scores(y[score],p,prior) for k,p in pp.items()}}
        yy.append(y[score]);tt.append(when[score]);threshold.append(np.full(score.sum(),prior))
        for k,p in pp.items():
            preds.setdefault(k,[]).append(p)
    yy,tt,threshold=map(np.concatenate,(yy,tt,threshold))
    assert len(yy)==43800
    assert np.all(tt[:-1]<tt[1:])
    pp={k:np.concatenate(p) for k,p in preds.items()}
    with np.load(Path("exotic54/private_predictions.npz"),allow_pickle=False) as ref:
        for aa,bb in ((tt,ref["t"]),(yy,ref["y"]),(threshold,ref["prior"]),(pp["ridge"],ref["cut"])):
            np.testing.assert_array_equal(aa,bb)
    flips={k:int(np.count_nonzero((v>threshold)!=(pp["ridge"]>threshold))) for k,v in pp.items()}
    blocks,inv=np.unique(month(tt),return_inverse=True)
    draws=np.random.default_rng(20261206).integers(len(blocks),size=(2000,len(blocks)))
    boot={}
    pooled={}
    for k,p in pp.items():
        cm=confusion(yy,p,threshold)
        boot[k]=ba(np.array([cm[inv==i].sum(0) for i in range(len(blocks))])[draws].sum(1))
        pooled[k]=scores(yy,p,threshold)
    paired={}
    for aa,b in CONTRASTS:
        delta=boot[aa]-boot[b]
        lower=float(np.quantile(delta,.05/3))
        wins=sum(f["scores"][aa]["ba"]>f["scores"][b]["ba"] for f in folds.values())
        paired[f"{aa}-{b}"]=dict(delta=pooled[aa]["ba"]-pooled[b]["ba"],ci95=np.quantile(delta,[.025,.975]).tolist(),lower=lower,wins=wins,passes=lower>0 and wins>=4)
    train=when<int(np.datetime64("2017","s").astype(int))-20*H1
    ranks={k:int(np.linalg.matrix_rank(a[train]-a[train].mean(0))) for k,a in extra.items()}
    live=activity[when>=int(np.datetime64("2017","s").astype(int))]
    active={str(k):int(live[:,i].sum()) for i,k in enumerate(LAGS)}
    active["any"]=int(live.any(axis=1).sum())
    h=sha256()
    proof={"t":tt,"y":yy,"prior":threshold,**pp}
    for k,v in proof.items():
        h.update(k.encode());h.update(v.tobytes())
    metrics=dict(protocol=PROTOCOL,source_sha256=SOURCE,minute_hashes=minute_hashes,n=len(yy),effective_train_rank=ranks,flips=flips,activated=active,numpy=np.__version__,pooled=pooled,paired=paired,folds=folds,predictions_content_sha256=h.hexdigest(),implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest())
    out.mkdir(parents=True,exist_ok=True)
    np.savez_compressed(out/"private_predictions.npz",**proof)
    (out/"metrics.json").write_text(json.dumps(metrics,indent=2,sort_keys=True)+"\n")
    print(json.dumps({"pooled":pooled,"paired":paired,"effective_train_rank":ranks,"flips":flips,"activated":active},sort_keys=True))


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--data",type=Path,default=Path("input"))
    p.add_argument("--out",type=Path,required=True)
    p.add_argument("--manifest",type=Path,required=True)
    cli=p.parse_args()
    run(cli.data,cli.out,cli.manifest)

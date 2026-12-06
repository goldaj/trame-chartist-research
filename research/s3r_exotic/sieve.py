"""SIEVE: top and bottom hats at two structural scales."""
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

PROTOCOL="11db9b73005aa7a0a2124cf1f33282f18511ec2a"
CONTROLS=("ridge","turned","linear")
CONTRASTS=tuple(("sieve",k) for k in CONTROLS)


def reduce(x,w,how):
    n=w//2
    z=np.pad(x,((0,0),(n,n)),mode="edge")
    v=np.lib.stride_tricks.sliding_window_view(z,w,axis=1)
    return how(v,axis=2)


def shape(x,w):
    opening=reduce(reduce(x,w,np.min),w,np.max)
    closing=reduce(reduce(x,w,np.max),w,np.min)
    return (x-opening)-(closing-x)


def process(r):
    scale=np.maximum(1.,np.abs(r).mean(1,keepdims=True))
    def path(u):
        return np.c_[np.zeros(len(u)),np.round(np.cumsum(u,axis=1),10)]
    x=path(r)
    turned=path(np.roll(r,7,axis=1))
    np.testing.assert_allclose(x[:,-1],turned[:,-1],atol=2e-9,rtol=0.)
    f={k:[] for k in ("sieve","turned","linear")}
    change=[]
    for w in (3,7):
        a,b,c=shape(x,w),shape(turned,w),2.*(x-reduce(x,w,np.mean))
        for k,v in (("sieve",a),("turned",b),("linear",c)):
            s=np.c_[v.mean(1),v[:,-5:].mean(1)]/scale
            f[k].append(np.clip(s,-4.,4.))
        change.append(np.sign(np.round(a.mean(1),10))!=np.sign(np.round(c.mean(1),10)))
    return {k:np.column_stack(v) for k,v in f.items()},np.column_stack(change)


def check():
    cut.check()
    u=np.array([[0.,0.,3.,0.,0.,-2.,0.,0.]])
    q=shape(u,3)
    assert q[0,2]==3. and q[0,5]==-2.
    np.testing.assert_array_equal(shape(-u,3),-q)
    np.testing.assert_array_equal(shape(np.full((1,21),2.5),7),0.)
    z=100.*np.exp(np.arange(26)/10.+.012*np.sin(np.arange(26)))
    j=np.array([20,21,22])
    a,_=extract(z,j)
    z[23:]*=41
    b,_=extract(z*3,j)
    for k in a:
        np.testing.assert_allclose(a[k],b[k],atol=2e-10)


def extract(p,j):
    q=p[j[:,None]+np.arange(-20,1)]
    returns=np.round(1e4*np.diff(np.log(q),axis=1),10)
    return process(returns)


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
    extra,states=extract(p,j)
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
    keep=when>=int(np.datetime64("2017","s").astype(int))
    z=states[keep]
    activated={"3":int(z[:,0].sum()),"7":int(z[:,1].sum()),"either":int(z.any(axis=1).sum())}
    h=sha256()
    proof={"t":tt,"y":yy,"prior":threshold,**pp}
    for k,v in proof.items():
        h.update(k.encode());h.update(v.tobytes())
    metrics=dict(protocol=PROTOCOL,source_sha256=SOURCE,minute_hashes=minute_hashes,n=len(yy),sign_diff=activated,numpy=np.__version__,pooled=pooled,paired=paired,folds=folds,predictions_content_sha256=h.hexdigest(),implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest())
    out.mkdir(parents=True,exist_ok=True)
    np.savez_compressed(out/"private_predictions.npz",**proof)
    (out/"metrics.json").write_text(json.dumps(metrics,indent=2,sort_keys=True)+"\n")
    print(json.dumps({"pooled":pooled,"paired":paired,"activated":activated},sort_keys=True))


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--data",type=Path,default=Path("input"))
    p.add_argument("--out",type=Path,required=True)
    p.add_argument("--manifest",type=Path,required=True)
    cli=p.parse_args()
    run(cli.data,cli.out,cli.manifest)

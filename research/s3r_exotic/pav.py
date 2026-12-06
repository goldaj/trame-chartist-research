"""PAV: compare isotonic up/down projections of the price history."""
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

PROTOCOL="a97dc9203ed96c5b1be862bf332af2a8a9233c5b"
CONTROLS=("ridge","turned","linear")
CONTRASTS=tuple(("pav",k) for k in CONTROLS)


def pav(x):
    means=[]
    sizes=[]
    for v in x:
        means.append(v)
        sizes.append(1)
        while len(means)>1 and means[-2]>means[-1]:
            m=means.pop()
            n=sizes.pop()
            p=sizes[-1]
            means[-1]=(p*means[-1]+n*m)/(p+n)
            sizes[-1]+=n
    return np.repeat(means,sizes)


def fit(x):
    return np.stack([pav(z) for z in x])


def lines(x):
    t=np.arange(x.shape[1],dtype=float)
    t-=t.mean()
    slope=(x@t)/(t@t)
    m=x.mean(1,keepdims=True)
    return (m+np.maximum(0.,slope)[:,None]*t,m+np.minimum(0.,slope)[:,None]*t)


def fields4(x,a,b):
    v=np.maximum(1.,x.var(1))
    u,w=x-a,x-b
    return np.c_[(u*u).mean(1)/v,(w*w).mean(1)/v,
                 np.clip(u[:,-1]/np.sqrt(v),-4.,4.),np.clip(w[:,-1]/np.sqrt(v),-4.,4.)]


def process(r):
    def path(u):
        return np.c_[np.zeros(len(u)),np.round(np.cumsum(u,axis=1),10)]
    x=path(r)
    turned=path(np.roll(r,7,axis=1))
    np.testing.assert_allclose(x[:,-1],turned[:,-1],atol=2e-9,rtol=0.)
    main=fields4(x,fit(x),-fit(-x))
    linear=fields4(x,*lines(x))
    assert np.all(main[:,:2]<=linear[:,:2]+1e-12)
    reverse=fields4(turned,fit(turned),-fit(-turned))
    def choice(v):
        return np.sign(np.round(v[:,1]-v[:,0],12))
    sign_diff=choice(main)!=choice(linear)
    return dict(pav=main,turned=reverse,linear=linear),np.c_[sign_diff,np.any(main[:,:2]<linear[:,:2]-1e-12,axis=1)]


def check():
    cut.check()
    u=np.array([[0.,2.,0.,3.],[2.,2.,2.,2.]])
    np.testing.assert_array_equal(fit(u),[[0.,1.,1.,3.],[2.,2.,2.,2.]])
    f,_=process(np.array([[2.,-2.,3.],[0.,0.,0.]]))
    g,_=process(-np.array([[2.,-2.,3.],[0.,0.,0.]]))
    np.testing.assert_allclose(f["pav"],g["pav"][:,[1,0,3,2]]*np.array([1.,1.,-1.,-1.]))
    np.testing.assert_array_equal(f["pav"][1],0.)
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
    activated={"sign_preference_changed":int(z[:,0].sum()),"any_smaller_projection_error":int(z[:,1].sum())}
    h=sha256()
    proof={"t":tt,"y":yy,"prior":threshold,**pp}
    for k,v in proof.items():
        h.update(k.encode());h.update(v.tobytes())
    metrics=dict(protocol=PROTOCOL,source_sha256=SOURCE,minute_hashes=minute_hashes,n=len(yy),projection_diagnostics=activated,numpy=np.__version__,pooled=pooled,paired=paired,folds=folds,predictions_content_sha256=h.hexdigest(),implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest())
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

"""NOISEWEIGHT: causal inverse-volatility training weights for CUT."""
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

PROTOCOL="7b10a2c44becac3bdf1c7699d33730f931773ae7"
CONTROLS=("ridge","active","turned")
CONTRASTS=tuple(("quiet",k) for k in CONTROLS)


def fit(a,b,y,w):
    w=w/w.sum()
    mean=a.mean(0)
    scale=np.maximum(1.,a.std(0))
    x=np.c_[np.ones(len(a)),(a-mean)/scale]
    z=np.c_[np.ones(len(b)),(b-mean)/scale]
    pen=np.diag([0.]+[.1]*a.shape[1])
    v=x.T*w
    coef=np.linalg.solve(v@x+pen,v@y)
    return np.clip(z@coef + y.mean()-w@y,0.,1.)


def rotation(w,t):
    m=month(t)
    turned=w.copy()
    for d in np.unique(m):
        early=m==d
        turned[early]=np.roll(w[early],int(early.sum())//2)
    return turned


def alternatives(a,b,y,vol,t):
    ratio=np.clip(vol/np.median(vol),.5,2.)
    w=1./ratio
    return {"quiet":fit(a,b,y,w),"active":fit(a,b,y,ratio),
            "turned":fit(a,b,y,rotation(w,t)),"half":fit(a,b,y,np.sqrt(w))}


def volscale(p,j):
    ret=1e4*np.diff(np.log(p[j[:,None]+np.arange(-20,1)]),axis=1)
    return np.maximum(.25,np.median(np.abs(ret),axis=1))


def check():
    cut.check()
    rng=np.random.default_rng(20261206)
    a=rng.standard_normal((20,4))
    y=np.arange(20)<6
    np.testing.assert_allclose(fit(a,a,y,np.ones(len(y))),ridge(a,a,y),atol=1e-14)
    np.testing.assert_allclose(fit(a*0.,a*0.,y,np.arange(1.,21.)),.3,atol=1e-14)
    t=np.arange(40)*86400
    w=np.arange(1.,41.)
    out=rotation(w,t)
    for k in np.unique(month(t)):
        ix=month(t)==k
        np.testing.assert_array_equal(np.sort(out[ix]),w[ix])
    assert not np.array_equal(out,w)
    p=100.*np.exp(np.arange(30)/10.)
    j=np.array([20,21,22])
    a=volscale(p,j)
    p[23:]*=41
    np.testing.assert_array_equal(volscale(p,j),a)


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
    volatility=volscale(p,j)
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
        pp.update(alternatives(x[train],x[score],y[train],volatility[train],when[train]-H1))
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
    h=sha256()
    proof={"t":tt,"y":yy,"prior":threshold,**pp}
    for k,v in proof.items():
        h.update(k.encode());h.update(v.tobytes())
    metrics=dict(protocol=PROTOCOL,source_sha256=SOURCE,minute_hashes=minute_hashes,n=len(yy),numpy=np.__version__,pooled=pooled,paired=paired,folds=folds,predictions_content_sha256=h.hexdigest(),implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest())
    out.mkdir(parents=True,exist_ok=True)
    np.savez_compressed(out/"private_predictions.npz",**proof)
    (out/"metrics.json").write_text(json.dumps(metrics,indent=2,sort_keys=True)+"\n")
    print(json.dumps({"pooled":pooled,"paired":paired},sort_keys=True))


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--data",type=Path,default=Path("input"))
    p.add_argument("--out",type=Path,required=True)
    p.add_argument("--manifest",type=Path,required=True)
    cli=p.parse_args()
    run(cli.data,cli.out,cli.manifest)

"""COTRAIN: native dual-venue examples with one unit of weight per hour."""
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

from research.s3r_exotic.binance_full import MONTHS,load_month
from research.s3r_exotic.reckon import record

PROTOCOL="4dd42270bfa5f443bd6b620ff533322adc2c4ede"
CONTROLS=("ridge","sharedlabel","sharedcurve")
CONTRASTS=tuple(("cotrain",k) for k in CONTROLS)


def other(when,prices):
    want=when[:,None]+H1*np.arange(-21,1)
    mat=np.array([[prices.get(v,np.nan) for v in row] for row in want])
    ok=(np.isfinite(mat)&(mat>0.)).all(1)
    old=np.log(np.where(ok[:,None],mat[:,:21],1.))
    x=np.c_[fields(1e4*np.diff(old,axis=1),4),clock(when-H1)[:,:4]]
    return x,mat[:,21]>mat[:,20],ok


def fit(a,b,y,u,v,ok):
    mu=a.mean(0)
    scale=np.maximum(1.,a.std(0))
    x,z,e=[np.c_[np.ones(len(f)),(f-mu)/scale] for f in (a,b,u[ok])]
    w=1.-.5*ok
    xx=x.T*w
    lhs=(xx@x+.5*e.T@e)/len(y)+np.diag([0.]+[.1]*a.shape[1])
    rhs=(xx@y+.5*(e.T@v[ok]))/len(y)
    return np.clip(z@np.linalg.solve(lhs,rhs),0.,1.)


def check():
    cut.check()
    rng=np.random.default_rng(42)
    a=rng.standard_normal((144,8))
    y=rng.random(144)>.5
    ok=rng.random(144)>.3
    np.testing.assert_allclose(fit(a,a,y,a,y,ok),ridge(a,a,y),atol=1e-14)
    v={k*H1:float(k+1) for k in range(40)}
    t=np.array([21,22])*H1
    x,z,m=other(t,v)
    assert m.all() and z.all()
    v[22*H1]*=.01
    w,n,p=other(t,v)
    np.testing.assert_array_equal(x,w)
    assert n[0] and not n[1] and p.all()
    v.pop(0)
    np.testing.assert_array_equal(other(t,v)[2],[False,True])

def scores(y,p,prior):
    return dict(ba=float(ba(confusion(y,p,prior).sum(0))),brier=float(np.mean((p-y)**2)))


def run(folder,out,private,root):
    check()
    assert sha256(files(folder,"H1")[0].read_bytes()).hexdigest()==SOURCE
    ts,p,v=read("H1",folder)
    j,k,has=cohort(ts,p,v)
    j,k=j[has],k[has]
    when=ts[j]+2*H1
    y=p[k]>p[j]
    ret=1e4*np.diff(np.log(p[j[:,None]+np.arange(-20,1)]),axis=1)
    hour=np.c_[fields(ret,4),clock(when-H1)[:,:4]]
    x=hour
    frozen,proof_hash=record(root,54)
    bn={}
    sources={}
    for m in MONTHS:
        info,vx=load_month(private,m,False)
        assert not bn.keys() & vx.keys()
        bn.update(vx)
        sources[m]=info["sha256"]
    yy,tt,threshold=[],[],[]
    preds={}
    folds={}
    for year in range(2017,2022):
        a,b=[int(np.datetime64(str(v),"s").astype(int)) for v in (year,year+1)]
        train=when<a-20*H1
        score=(when>=a)&(when<b)
        assert when[train].max()+20*H1<when[score].min() and when[score].max()<int(np.datetime64("2022","s").astype(int))
        prior=float(y[train].mean())
        tx,sx,yt=x[train],x[score],y[train]
        alt,yb,ok=other(when[train],bn)
        coverage=int(ok.sum())
        pp={"ridge":ridge(tx,sx,yt),"cut":frozen["cut"][(frozen["t"]>=a)&(frozen["t"]<b)],
            "cotrain":fit(tx,sx,yt,alt,yb,ok),
            "sharedcurve":fit(tx,sx,yt,tx,yb,ok),
            "sharedlabel":fit(tx,sx,yt,alt,yt,ok)}
        folds[str(year)]={"n":int(score.sum()),"train_n":int(train.sum()),"prior":prior,"binance_training_n":coverage,
            "scores":{k:scores(y[score],p,prior) for k,p in pp.items()}}
        yy.append(y[score]);tt.append(when[score]);threshold.append(np.full(score.sum(),prior))
        for k,p in pp.items():
            preds.setdefault(k,[]).append(p)
    yy,tt,threshold=map(np.concatenate,(yy,tt,threshold))
    assert len(yy)==43800
    assert np.all(tt[:-1]<tt[1:])
    pp={k:np.concatenate(p) for k,p in preds.items()}
    for aa,bb in ((tt,frozen["t"]),(yy,frozen["y"]),(threshold,frozen["prior"]),(pp["cut"],frozen["cut"])):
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
    metrics=dict(protocol=PROTOCOL,source_sha256=SOURCE,baseline_content_sha256=proof_hash,binance_hashes=sources,n=len(yy),numpy=np.__version__,pooled=pooled,paired=paired,folds=folds,predictions_content_sha256=h.hexdigest(),implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest())
    out.mkdir(parents=True,exist_ok=True)
    np.savez_compressed(out/"private_predictions.npz",**proof)
    (out/"metrics.json").write_text(json.dumps(metrics,indent=2,sort_keys=True)+"\n")
    print(json.dumps({"pooled":pooled,"paired":paired},sort_keys=True))


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--data",type=Path,default=Path("input"))
    p.add_argument("--out",type=Path,required=True)
    p.add_argument("--root",type=Path,default=Path("."))
    p.add_argument("--private",type=Path,required=True)
    cli=p.parse_args()
    run(cli.data,cli.out,cli.private,cli.root)

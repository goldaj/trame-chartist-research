"""MAGNITUDE: normalized continuous returns as an auxiliary forecasting target."""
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

PROTOCOL="5d61483db0c65951a72a215b3915eb80648d7d26"
CONTROLS=("binaryshort","perm","ridge")
CONTRASTS=tuple(("magnitude",k) for k in CONTROLS)


def continuous(a,b,y):
    norm=np.maximum(1.,a.std(0))
    mean=a.mean(0)
    x=np.c_[np.ones(len(a)),(a-mean)/norm]
    z=np.c_[np.ones(len(b)),(b-mean)/norm]
    f=np.linalg.solve(x.T@x/len(y)+np.diag([0.]+[.1]*a.shape[1]),x.T@y/len(y))
    return z@f


def probability(z,error):
    a=np.sort(error)
    k=len(a)-np.searchsorted(a,-z,side="right")
    return (k+.5)/(len(a)+1.)


def predict(x,y,ret,t,train,score):
    t0=t[train][int(train.sum())*3//4]
    fit=train&(t<t0-20*H1)
    cal=train&(t>=t0)
    assert t[fit].max()+20*H1<t[cal].min() and t[cal].max()+20*H1<t[score].min()
    out={}
    for name,cap in (("magnitude",1.),("wide",3.),("perm",1.)):
        r=np.clip(ret,-cap,cap)
        auxiliary=r[fit].copy()
        if name=="perm":
            nz=auxiliary!=0.
            auxiliary[nz]=np.sign(auxiliary[nz])*np.random.default_rng(20261206).permutation(np.abs(auxiliary[nz]))
        val=continuous(x[fit],x[cal],auxiliary)
        z=continuous(x[fit],x[score],auxiliary)
        out[name]=probability(z,r[cal]-val)
    out["binaryshort"]=ridge(x[fit],x[score],y[fit])
    return out,{"fit":int(fit.sum()),"cal":int(cal.sum())}


def check():
    cut.check()
    np.testing.assert_array_equal(probability(np.array([-3.,0.,3.]),np.array([0.,-2.,2.])),[.125,.375,.875])
    rng=np.random.default_rng(42)
    x=rng.normal(size=(500,7))
    rr=rng.random(500)-.5
    rr[225]=0.
    y=rr>0
    ix=np.arange(500)
    t=ix*H1
    tr=ix<350;sc=ix>=375
    a,_=predict(x,y,rr,t,tr,sc)
    y[sc]=~y[sc]
    rr[sc]*=20.
    b,_=predict(x,y,rr,t,tr,sc)
    for k in a:
        np.testing.assert_array_equal(a[k],b[k])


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
    auxiliary=(1e4*np.log(p[k]/p[j]))/np.maximum(.25,np.median(np.abs(ret),axis=1))
    hour=np.c_[fields(ret,4),clock(when-H1)[:,:4]]
    pv,ok=cut.pivot_describe(ts[j],p[j],mt,mp)
    f,mask=cut.describe(ts[j],p[j],mt,mp)
    np.testing.assert_array_equal(ok,mask)
    x=np.c_[hour,pv["whole"],compact(f["cushion"])["post"]]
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
        extra,counts=predict(x,y,auxiliary,when,train,score)
        pp.update(extra)
        folds[str(year)]={"n":int(score.sum()),"train_n":int(train.sum()),"prior":prior,"inner":counts,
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

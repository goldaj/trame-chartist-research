"""BASIS-H1: verified inter-venue return contrasts at matched availability."""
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
from research.s3r_d1.basis import contrast

PROTOCOL="943a4288b9edab36998670892d184eb2d598ed79"
CONTROLS=("same_train","bitstamp","delayed")
CONTRASTS=tuple(("basis",k) for k in CONTROLS)
LAGS=np.array([0,1,6,24,72])


def returns(t,p):
    grid=t[:,None]-LAGS*H1
    v=np.array([[p.get(k,np.nan) for k in row] for row in grid])
    ok=(np.isfinite(v)&(v>0)).all(1)
    z=np.log(np.where(ok[:,None],v,1.))
    return z[:,:1]-z[:,1:],ok


def marks(origin,bs,bn):
    t=origin-H1
    rbs,v0=returns(t,bs)
    rbn,v1=returns(t,bn)
    wbs,w0=returns(t-24*H1,bs)
    wbn,w1=returns(t-24*H1,bn)
    d=np.abs(rbs).sum(1,keepdims=True)
    return {"basis":contrast(rbs,rbn),"bitstamp":np.divide(rbs,d,out=np.zeros_like(rbs),where=d>0.),
            "delayed":contrast(wbs,wbn)},v0&v1&w0&w1


def check():
    cut.check()
    p={i*H1:float(i+1) for i in range(250)}
    q={k:v**2 for k,v in p.items()}
    at=np.array([230*H1])
    a,m=marks(at,p,q)
    assert m[0] and np.all(a["basis"]>0)
    q[230*H1]*=200
    b,n=marks(at,p,q)
    for k in a:
        np.testing.assert_array_equal(a[k],b[k])
    q.pop((229-24)*H1)
    assert not marks(at,p,q)[1].any()


def scores(y,p,prior):
    return dict(ba=float(ba(confusion(y,p,prior).sum(0))),brier=float(np.mean((p-y)**2)))


def run(folder,out,manifest,private):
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
    bs=dict(zip(ts+H1,p))
    bn={}
    sources={}
    for m in MONTHS:
        info,vx=load_month(private,m,False)
        assert not bn.keys() & vx.keys()
        bn.update(vx)
        sources[m]=info["sha256"]
    vars,have=marks(when-H1,bs,bn)
    inp={"same_train":x,**{k:np.c_[x,y] for k,y in vars.items()}}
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
        n=(train&have).sum()
        for name,f in inp.items():
            overlap=score&have
            z=pp["ridge"].copy()
            if n>=720 and overlap.any():
                z[have[score]]=ridge(f[train&have],f[overlap],y[train&have])
            pp[name]=z
        folds[str(year)]={"n":int(score.sum()),"train_n":int(train.sum()),"prior":prior,"matched_training_n":int(n),"matched_test_n":int((score&have).sum()),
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
    metrics=dict(protocol=PROTOCOL,source_sha256=SOURCE,minute_hashes=minute_hashes,binance_hashes=sources,n=len(yy),numpy=np.__version__,pooled=pooled,paired=paired,folds=folds,predictions_content_sha256=h.hexdigest(),implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest())
    out.mkdir(parents=True,exist_ok=True)
    np.savez_compressed(out/"private_predictions.npz",**proof)
    (out/"metrics.json").write_text(json.dumps(metrics,indent=2,sort_keys=True)+"\n")
    print(json.dumps({"pooled":pooled,"paired":paired},sort_keys=True))


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--data",type=Path,default=Path("input"))
    p.add_argument("--out",type=Path,required=True)
    p.add_argument("--manifest",type=Path,required=True)
    p.add_argument("--private",type=Path,required=True)
    cli=p.parse_args()
    run(cli.data,cli.out,cli.manifest,cli.private)

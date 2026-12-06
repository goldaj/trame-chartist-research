"""RESERVOIR: fixed recurrent memory with three token widths."""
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

PROTOCOL="8ed07d7f666f7551b40fc059e8731acc137008f0"
from research.s3r_exotic.biscale import rescale


WIDTHS=(4,16,64)

def contrasts():
    return tuple((f"echo{m}",b) for m in WIDTHS for b in ("ridge",f"turned{m}",f"linear{m}"))

def encode(u,w,b,nonlinear):
    z=np.zeros((len(u),len(b)))
    for i in range(u.shape[1]):
        z=.75*np.roll(z,1,axis=1)+u[:,i]@w+b
        if nonlinear:
            z=np.tanh(z)
    return z


def features(r):
    scale=np.maximum(.25,np.median(np.abs(r),axis=1,keepdims=True))
    u=np.stack((np.clip(r/scale,-4.,4.),np.sign(r)),axis=2)
    rng=np.random.default_rng(20261206)
    perm=rng.permutation(20)
    out={}
    for m in WIDTHS:
        w=rng.normal(0,.45,size=(2,m));b=rng.normal(0,.2,size=m)
        out[f"echo{m}"]=encode(u,w,b,True)
        out[f"turned{m}"]=encode(u[:,perm],w,b,True)
        out[f"linear{m}"]=encode(u,w,b,False)
    return out


def check():
    cut.check()
    u=np.ones((2,20))
    u[0,[-1,-3]]=[2.,-1.]
    u[1,[-1,-3]]=[-1.,2.]
    a=features(u)
    assert not np.array_equal(a["echo4"][0],a["echo4"][1])
    z=features(u*10.)
    for k in a:
        np.testing.assert_array_equal(a[k],z[k])
    price=100.*np.exp(np.arange(26)/10.+.012*np.sin(np.arange(26)))
    j=np.array([20,21,22])
    a=extract(price,j)
    price[23:]*=41
    b=extract(price*3,j)
    for k in a:
        np.testing.assert_allclose(a[k],b[k],atol=2e-10)
    r=np.array([True,True,False])
    good,_=rescale(a["echo4"],r)
    v=a["echo4"].copy(); v[2]*=500.
    new,_=rescale(v,r)
    np.testing.assert_array_equal(good[:2],new[:2])


def extract(p,j):
    q=p[j[:,None]+np.arange(-20,1)]
    returns=np.round(1e4*np.diff(np.log(q),axis=1),8)
    return features(returns)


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
    extra=extract(p,j)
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
        for k,f in extra.items():
            g,_=rescale(f,train)
            a=np.c_[x,g]
            pp[k]=ridge(a[train],a[score],y[train])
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
    for aa,b in contrasts():
        delta=boot[aa]-boot[b]
        lower=float(np.quantile(delta,.05/9))
        wins=sum(f["scores"][aa]["ba"]>f["scores"][b]["ba"] for f in folds.values())
        paired[f"{aa}-{b}"]=dict(delta=pooled[aa]["ba"]-pooled[b]["ba"],ci95=np.quantile(delta,[.025,.975]).tolist(),lower=lower,wins=wins,passes=lower>0 and wins>=4)
    train=when<int(np.datetime64("2017","s").astype(int))-20*H1
    ranks={k:int(np.linalg.matrix_rank(a[train]-a[train].mean(0))) for k,a in extra.items()}
    qualified={k:all(v["passes"] for j,v in paired.items() if j.startswith(k+"-")) for k in ("echo4","echo16","echo64")}
    h=sha256()
    proof={"t":tt,"y":yy,"prior":threshold,**pp}
    for k,v in proof.items():
        h.update(k.encode());h.update(v.tobytes())
    metrics=dict(protocol=PROTOCOL,source_sha256=SOURCE,minute_hashes=minute_hashes,n=len(yy),effective_train_rank=ranks,flips=flips,qualified=qualified,numpy=np.__version__,pooled=pooled,paired=paired,folds=folds,predictions_content_sha256=h.hexdigest(),implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest())
    out.mkdir(parents=True,exist_ok=True)
    np.savez_compressed(out/"private_predictions.npz",**proof)
    (out/"metrics.json").write_text(json.dumps(metrics,indent=2,sort_keys=True)+"\n")
    print(json.dumps({"pooled":pooled,"paired":paired,"effective_train_rank":ranks,"flips":flips,"qualified":qualified},sort_keys=True))


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--data",type=Path,default=Path("input"))
    p.add_argument("--out",type=Path,required=True)
    p.add_argument("--manifest",type=Path,required=True)
    cli=p.parse_args()
    run(cli.data,cli.out,cli.manifest)

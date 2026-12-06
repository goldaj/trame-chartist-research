"""DIEDRE: compositional order in the dihedral group of a seven-cycle."""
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

PROTOCOL="be258582d84b683c8729ea50e7a67925882e5c58"
CONTROLS=("ridge","reverse","commute","plain")
CONTRASTS=tuple(("diedre",k) for k in CONTROLS)


def process(r,price):
    fs={k:[] for k in ("diedre","reverse","commute","plain")}
    states=[]
    for w in (8,20):
        u=r[:,-w:]
        hist=price[:,-w-1:-1]
        s=np.sign(u).astype(int)
        eps=np.where(np.abs(u)>np.median(np.abs(u),axis=1,keepdims=True),-1,1)
        parity=eps.prod(1)
        true=np.zeros(len(r),dtype=int); rev=true.copy()
        for i in range(w):
            true=(eps[:,i]*true+s[:,i])%7
            rev=(eps[:,w-1-i]*rev+s[:,w-1-i])%7
        for k,q in (("diedre",true),("reverse",rev),("commute",s.sum(1)%7)):
            angle=q*(2*np.pi/7)
            fs[k].append(np.c_[np.cos(angle),np.sin(angle),parity])
        fs["plain"].append(np.c_[np.sign(price[:,-1:]-hist).mean(1),s.mean(1),(s*(eps<0)).mean(1)])
        states.append(np.c_[true,parity])
    return {k:np.column_stack(v) for k,v in fs.items()},np.column_stack(states)


def check():
    cut.check()
    # Force a strict strong/weak separation in both windows.
    u=np.array([[.1]*18+[.3,.1],[.1]*18+[.1,.3]])
    p=np.c_[np.ones(2),np.exp(np.cumsum(u,axis=1))]
    a,_=process(u,p)
    np.testing.assert_array_equal(np.sort(u[0]),np.sort(u[1]))
    assert np.isclose(p[0,-1],p[1,-1])
    assert not np.array_equal(a["diedre"][0],a["diedre"][1])
    np.testing.assert_array_equal(a["commute"][0],a["commute"][1])
    price=100.*np.exp(np.arange(26)/10.+.012*np.sin(np.arange(26)))
    j=np.array([20,21,22])
    a,_=extract(price,j)
    price[23:]*=41
    b,_=extract(price*3,j)
    for k in a:
        np.testing.assert_allclose(a[k],b[k],atol=1e-12)


def extract(p,j):
    q=p[j[:,None]+np.arange(-20,1)]
    returns=np.round(1e4*np.diff(np.log(q),axis=1),10)
    return process(returns,q)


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
        lower=float(np.quantile(delta,.05/4))
        wins=sum(f["scores"][aa]["ba"]>f["scores"][b]["ba"] for f in folds.values())
        paired[f"{aa}-{b}"]=dict(delta=pooled[aa]["ba"]-pooled[b]["ba"],ci95=np.quantile(delta,[.025,.975]).tolist(),lower=lower,wins=wins,passes=lower>0 and wins>=4)
    keep=when>=int(np.datetime64("2017","s").astype(int))
    z=states[keep]
    cardinality={"8":len(np.unique(z[:,:2],axis=0)),"20":len(np.unique(z[:,2:],axis=0)),"joint":len(np.unique(z,axis=0))}
    h=sha256()
    proof={"t":tt,"y":yy,"prior":threshold,**pp}
    for k,v in proof.items():
        h.update(k.encode());h.update(v.tobytes())
    metrics=dict(protocol=PROTOCOL,source_sha256=SOURCE,minute_hashes=minute_hashes,n=len(yy),cardinality=cardinality,numpy=np.__version__,pooled=pooled,paired=paired,folds=folds,predictions_content_sha256=h.hexdigest(),implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest())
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

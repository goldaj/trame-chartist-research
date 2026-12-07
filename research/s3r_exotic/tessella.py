"""TESSELLA: train-only conditional ranks."""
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

PROTOCOL="3303c26a72e34d9ec15553fe7f2b3195fc4d289c"
CONTROLS=("ridge","pooled","raw")
CONTRASTS=tuple(("tessella",k) for k in CONTROLS)


RET=np.r_[0:4,8:22]


def ranks(ref,z):
    out=[]
    for a,b in zip(ref.T,z.T):
        s=np.sort(a)
        lo=np.searchsorted(s,b,"left")
        hi=np.searchsorted(s,b,"right")
        out.append(4.*((lo+hi)/(2.*len(s))-.5))
    return np.column_stack(out)


def design(ref,z,v,w):
    limits=np.quantile(v,[1/3,2/3])
    a,b=np.searchsorted(limits,v,"right"),np.searchsorted(limits,w,"right")
    allx=np.r_[ref,z]
    group=np.r_[a,b]
    bits=np.c_[group==1,group==2]
    pooled=allx.copy()
    pooled[:,RET]=ranks(ref[:,RET],allx[:,RET])
    local=pooled.copy()
    for i in range(3):
        q=a==i
        use=group==i
        if q.any() and use.any():
            local[np.ix_(use,RET)]=ranks(ref[q][:,RET],allx[use][:,RET])
    return {"tessella":np.c_[local,bits],"pooled":np.c_[pooled,bits],
            "raw":np.c_[allx,bits]},np.bincount(a,minlength=3)


def check():
    cut.check()
    v=np.arange(9)
    ref=np.tile(np.r_[-4.,-3.,-2.,0.,0.,0.,2.,3.,4.][:,None],(1,22))
    z=np.zeros((3,22))
    w=np.array([0.,4.,8.])
    f,g=design(ref,z,v,w)
    np.testing.assert_array_equal(f["tessella"][-3:,0],[2.,0.,-2.])
    np.testing.assert_array_equal(f["pooled"][-3:,0],0.)
    q,_=design(ref,np.c_[z,np.zeros((3,0))][:1],v,w[:1])
    for k in f:
        np.testing.assert_array_equal(q[k][-1],f[k][-3])
    np.testing.assert_array_equal(ranks(z,z),0.)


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
    assert x.shape[1]==22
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
        v=np.abs(ret).mean(1)
        arms,counts=design(x[train],x[score],v[train],v[score])
        m=int(train.sum())
        pp.update({k:ridge(f[:m],f[m:],y[train]) for k,f in arms.items()})
        folds[str(year)]={"n":int(score.sum()),"train_n":int(train.sum()),"prior":prior,
            "regime_counts":counts.tolist(),"scores":{k:scores(y[score],p,prior) for k,p in pp.items()}}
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
    r=pp["ridge"]>threshold
    q=pp["tessella"]>threshold
    active={"absolute_delta_bound":float(.5*((r[yy]!=q[yy]).mean()+(r[~yy]!=q[~yy]).mean()))}
    ranks=[v["regime_counts"] for v in folds.values()]
    h=sha256()
    proof={"t":tt,"y":yy,"prior":threshold,**pp}
    for k,v in proof.items():
        h.update(k.encode());h.update(v.tobytes())
    metrics=dict(protocol=PROTOCOL,source_sha256=SOURCE,minute_hashes=minute_hashes,n=len(yy),regime_counts=ranks,flips=flips,activated=active,numpy=np.__version__,pooled=pooled,paired=paired,folds=folds,predictions_content_sha256=h.hexdigest(),implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest())
    out.mkdir(parents=True,exist_ok=True)
    np.savez_compressed(out/"private_predictions.npz",**proof)
    (out/"metrics.json").write_text(json.dumps(metrics,indent=2,sort_keys=True)+"\n")
    print(json.dumps({"pooled":pooled,"paired":paired,"regime_counts":counts.tolist(),"flips":flips,"activated":active},sort_keys=True))


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--data",type=Path,default=Path("input"))
    p.add_argument("--out",type=Path,required=True)
    p.add_argument("--manifest",type=Path,required=True)
    cli=p.parse_args()
    run(cli.data,cli.out,cli.manifest)

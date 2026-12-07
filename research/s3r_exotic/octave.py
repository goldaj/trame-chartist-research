"""OCTAVE: intervals in relative amplitudes modulo an octave."""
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

PROTOCOL="cc0b3213215fa508621562897359ab8d9d2a525f"
CONTROLS=("ridge","turned","similar")
CONTRASTS=tuple(("octave",k) for k in CONTROLS)


def pair(x,y,periodic=True):
    ok=(x!=0.)&(y!=0.)
    dist=np.log2(np.where(ok,np.abs(y),1.))-np.log2(np.where(ok,np.abs(x),1.))
    w=(1.+np.cos(2.*np.pi*dist))/2. if periodic else np.exp(-dist*dist)
    w*=ok
    return np.c_[(w*np.sign(y)).mean(1),(w*np.sign(x)*np.sign(y)).mean(1)]


def features(r):
    out={k:[] for k in ("octave","turned","similar")}
    for lag in (1,3):
        x,y=r[:,:-lag],r[:,lag:]
        out["octave"].append(pair(x,y))
        out["turned"].append(pair(np.roll(x,5,axis=1),y))
        out["similar"].append(pair(x,y,False))
    return {k:np.column_stack(v) for k,v in out.items()}


def check():
    cut.check()
    q=np.array([[1.],[1.],[1.],[0.]])
    r=np.array([[2.],[np.sqrt(2.)],[-4.],[1.]])
    a=pair(q,r)
    np.testing.assert_allclose(a,[[1.,1.],[0.,0.],[-1.,-1.],[0.,0.]],atol=1e-14)
    np.testing.assert_allclose(a,pair(200*q,200*r),atol=1e-14)
    assert pair(q,r,False)[0,0]<a[0,0]
    p=np.exp(np.arange(26)*.01+.012*np.sin(np.arange(26)))
    j=np.array([20,21,22])
    a=extract(p,j)
    p[23:]*=41
    b=extract(3*p,j)
    for k in a:
        np.testing.assert_allclose(a[k],b[k],atol=2e-10)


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
    r=pp["ridge"]>threshold
    q=pp["octave"]>threshold
    active={"absolute_delta_bound":float(.5*((r[yy]!=q[yy]).mean()+(r[~yy]!=q[~yy]).mean()))}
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

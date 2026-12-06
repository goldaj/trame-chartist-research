"""ACCORDAGE: local curvature under two bounded synthetic perturbations."""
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

PROTOCOL="edc259e30725777c6ae5fcbe6797e93a272bc8aa"
CONTROLS=("ridge","scrambled","margin")
CONTRASTS=tuple(("accordage",k) for k in CONTROLS)


def process(r):
    fs={k:[] for k in ("accordage","scrambled","margin")}
    states=[]
    rng=np.random.default_rng(20261206)
    for w in (8,20):
        u=r[:,-w:]
        radius=.25*np.median(np.abs(u),axis=1,keepdims=True)
        tri=1.-np.abs(np.linspace(-1.,1.,w+1))
        shuffled=tri.copy()
        shuffled[1:-1]=tri[1:-1][rng.permutation(w-1)]
        assert tri[0]==tri[-1]==shuffled[0]==shuffled[-1]==0.
        assert np.array_equal(np.sort(tri),np.sort(shuffled))
        curv=np.round(np.diff(u,axis=1),10)
        before=np.sign(curv)
        for k,shape in (("accordage",tri),("scrambled",shuffled)):
            deformation=radius*np.diff(shape,n=2)[None,:]
            plus=np.sign(np.round(curv+deformation,10))
            minus=np.sign(np.round(curv-deformation,10))
            changed=((plus!=before).sum(1)+(minus!=before).sum(1))/(2*(w-1))
            field=np.c_[changed,(plus-minus).sum(1)/(2*(w-1))]
            fs[k].append(field)
            if k=="accordage":
                # Piecewise-linear arch can affect discrete curvature at its apex only.
                mid=w//2-1
                delta=(4./w)*radius[:,0]
                b0=before[:,mid]
                pp=np.sign(np.round(curv[:,mid]-delta,10))
                mm=np.sign(np.round(curv[:,mid]+delta,10))
                direct=np.c_[((pp!=b0).astype(int)+(mm!=b0))/(2*(w-1)),
                             (pp-mm)/(2*(w-1))]
                np.testing.assert_array_equal(field,direct)
        fs["margin"].append(np.c_[(np.abs(curv)<=radius).mean(1),before.mean(1)])
        states.append(fs["accordage"][-1][:,0]>0)
    return {k:np.column_stack(v) for k,v in fs.items()},np.column_stack(states)


def check():
    cut.check()
    flat=np.zeros((1,20))
    a,_=process(flat)
    np.testing.assert_array_equal(a["accordage"],0.)
    trend=np.ones((1,20))
    a,b=process(trend)
    assert b.all() and (a["accordage"][0,1::2]<0).all()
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
    activated={"8":int(z[:,0].sum()),"20":int(z[:,1].sum()),"either":int(z.any(axis=1).sum())}
    h=sha256()
    proof={"t":tt,"y":yy,"prior":threshold,**pp}
    for k,v in proof.items():
        h.update(k.encode());h.update(v.tobytes())
    metrics=dict(protocol=PROTOCOL,source_sha256=SOURCE,minute_hashes=minute_hashes,n=len(yy),activated=activated,numpy=np.__version__,pooled=pooled,paired=paired,folds=folds,predictions_content_sha256=h.hexdigest(),implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest())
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

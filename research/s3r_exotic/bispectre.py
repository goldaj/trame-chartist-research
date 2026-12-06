"""BISPECTRE: phase coupling among the lowest H1 harmonics."""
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

PROTOCOL="b1bd189e1f538d25e9d3f0f17c4ade9dfd0fabd7"
CONTROLS=("ridge","phase_null","power")
CONTRASTS=tuple(("bispectre",k) for k in CONTROLS)


def modes(r):
    normal=np.sqrt(20*(r*r).sum(1,keepdims=True))
    z=np.fft.rfft(r,axis=1)[:,1:5]
    return np.divide(z,normal,where=normal>0,out=np.zeros_like(z))


def interaction(z):
    a=z[:,0]**2*z[:,1].conj()
    b=z[:,0]*z[:,1]*z[:,2].conj()
    return np.c_[a.real,a.imag,b.real,b.imag]


def process(r,t):
    z=modes(r)
    phases=np.stack([np.random.default_rng(np.random.SeedSequence([20261206,int(j)])).uniform(0,2*np.pi,4) for j in t])
    mixed=z*np.exp(1j*phases)
    np.testing.assert_allclose(np.abs(z),np.abs(mixed),atol=1e-14)
    return dict(bispectre=interaction(z),phase_null=interaction(mixed),power=np.abs(z))


def check():
    cut.check()
    w=np.arange(20)*2*np.pi/20
    a=np.cos(w)+np.cos(2*w)
    b=np.cos(w)+np.sin(2*w)
    z=modes(np.stack([a,b]))
    np.testing.assert_allclose(np.abs(z[0]),np.abs(z[1]),atol=1e-14)
    assert not np.allclose(interaction(z)[0],interaction(z)[1])
    np.testing.assert_allclose(interaction(z),interaction(modes(np.roll(np.stack([a,b]),7,axis=1))),atol=1e-14)
    p=100.*np.exp(np.arange(26)/10.+.012*np.sin(np.arange(26)))
    j=np.array([20,21,22])
    a=extract(p,j,j*H1)
    p[23:]*=41
    b=extract(p*3,j,j*H1)
    for k in a:
        np.testing.assert_allclose(a[k],b[k],atol=2e-10)


def extract(p,j,t):
    q=p[j[:,None]+np.arange(-20,1)]
    returns=np.round(1e4*np.diff(np.log(q),axis=1),10)
    return process(returns,t)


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
    extra=extract(p,j,when-H1)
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
    train=when<int(np.datetime64("2017","s").astype(int))-20*H1
    ranks={k:int(np.linalg.matrix_rank(a[train]-a[train].mean(0))) for k,a in extra.items()}
    h=sha256()
    proof={"t":tt,"y":yy,"prior":threshold,**pp}
    for k,v in proof.items():
        h.update(k.encode());h.update(v.tobytes())
    metrics=dict(protocol=PROTOCOL,source_sha256=SOURCE,minute_hashes=minute_hashes,n=len(yy),effective_train_rank=ranks,numpy=np.__version__,pooled=pooled,paired=paired,folds=folds,predictions_content_sha256=h.hexdigest(),implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest())
    out.mkdir(parents=True,exist_ok=True)
    np.savez_compressed(out/"private_predictions.npz",**proof)
    (out/"metrics.json").write_text(json.dumps(metrics,indent=2,sort_keys=True)+"\n")
    print(json.dumps({"pooled":pooled,"paired":paired,"effective_train_rank":ranks},sort_keys=True))


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--data",type=Path,default=Path("input"))
    p.add_argument("--out",type=Path,required=True)
    p.add_argument("--manifest",type=Path,required=True)
    cli=p.parse_args()
    run(cli.data,cli.out,cli.manifest)

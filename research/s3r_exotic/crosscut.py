"""CROSSCUT-H1: pairwise intersections between canonical CUT fields."""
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

PROTOCOL="536387a1a5941c68d494a65616833603944b1734"
CONTROLS=("ridge","turned","linear")
CONTRASTS=tuple(("crosscut",k) for k in CONTROLS)


from research.s3r_d1.crosscut import designs,check as check_crosscut


def align(t):
    want=t-24*H1
    pos=np.minimum(np.searchsorted(t,want),len(t)-1)
    return pos,t[pos]==want


def check():
    cut.check()
    check_crosscut()
    t=np.arange(80)*H1
    idx,ok=align(t)
    assert not ok[:24].any()
    np.testing.assert_array_equal(idx[24:],np.arange(56))
    keep=np.arange(80)!=30
    _,ok=align(t[keep])
    assert not ok[np.flatnonzero(t[keep]==54*H1)[0]]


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
    pos,ok=align(when)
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
        tr=designs(x[train],x[train],x[pos[train]],ok[train])
        ev=designs(x[train],x[score],x[pos[score]],ok[score])
        pp.update({k:ridge(f,ev[k],y[train]) for k,f in tr.items()})
        ranks={k:int(np.linalg.matrix_rank(f-f.mean(0))) for k,f in tr.items()}
        folds[str(year)]={"n":int(score.sum()),"train_n":int(train.sum()),"prior":prior,
            "effective_train_rank":ranks,"scores":{k:scores(y[score],p,prior) for k,p in pp.items()}}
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
    q=pp["crosscut"]>threshold
    active={"covered":int(ok[when>=int(np.datetime64("2017","s").astype(int))].sum()),
            "absolute_delta_bound":float(.5*((r[yy]!=q[yy]).mean()+(r[~yy]!=q[~yy]).mean()))}
    ranks={k:[a["effective_train_rank"][k] for a in folds.values()] for k in ("crosscut","linear","turned")}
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

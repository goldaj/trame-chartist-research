"""WINDING-H1: angular traversal in the completed hour of minute data."""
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

PROTOCOL="6020f1e1e619fc8cf466a3c34ca86d21ed7690ee"
CONTROLS=("ridge","turned","area")
CONTRASTS=tuple(("winding",k) for k in CONTROLS)


from research.s3r_d1.winding import glyph,check as check_d1


def extract(starts,mt,mp,mv):
    grid=starts[:,None]+60*np.arange(12,60)
    pos=np.minimum(np.searchsorted(mt,grid),len(mt)-1)
    ok=np.all(mt[pos]==grid,axis=1)&np.isfinite(mp[pos]).all(1)&np.all(mp[pos]>0,axis=1)
    ok&=np.isfinite(mv[pos]).all(1)&np.all(mv[pos]>=0,axis=1)
    p=mp[pos[ok]]
    v=mv[pos[ok]]
    out={k:[] for k in ("winding","turned","area")}
    for n in (12,48):
        pv=np.round(1e4*np.diff(np.log(p[:,-n:]),axis=1),8)
        q=np.c_[np.zeros(len(p)),np.cumsum(pv,axis=1)]
        vv=v[:,-n:]
        for k,b in (("winding",glyph(q,vv)),("turned",glyph(q,np.roll(vv,5,axis=1))),("area",glyph(q,vv,True))):
            a=np.zeros((len(starts),2));a[ok]=b
            out[k].append(a)
    return {k:np.column_stack((*v,ok)) for k,v in out.items()},ok


def check():
    cut.check()
    check_d1()
    t=np.arange(100)*60
    p=np.exp(np.sin(np.arange(len(t))*.25)*.01)
    v=3.+np.cos(np.arange(len(t))*.18)
    z=np.array([0])
    a,ok=extract(z,t,p,v)
    assert ok.all()
    p[60:]*=41
    v[60:]*=19
    b,_=extract(z,t,3*p,4*v)
    for k in a:
        np.testing.assert_array_equal(a[k],b[k])
    keep=(t!=30*60)
    c,ok=extract(z,t[keep],p[keep],v[keep])
    assert not ok.any() and all(not v.any() for v in c.values())


def scores(y,p,prior):
    return dict(ba=float(ba(confusion(y,p,prior).sum(0))),brier=float(np.mean((p-y)**2)))


def run(folder,out,manifest):
    check()
    assert sha256(files(folder,"H1")[0].read_bytes()).hexdigest()==SOURCE
    minute_hashes=cut.validate_minute_sources(folder,manifest)
    ts,p,v=read("H1",folder)
    mt,mp,mv=read("M1",folder)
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
    extra,available=extract(ts[j],mt,mp,mv)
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
        scat={k:np.maximum(.001,f[train,:4].std(0)) for k,f in extra.items()}
        for k,f in extra.items():
            design=np.c_[x,f[:,:4]/scat[k],f[:,4:]]
            pp[k]=ridge(design[train],design[score],y[train])
        folds[str(year)]={"n":int(score.sum()),"train_n":int(train.sum()),"prior":prior,"feature_scales":{k:v.tolist() for k,v in scat.items()},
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
    q=pp["winding"]>threshold
    active={"absolute_delta_bound":float(.5*((r[yy]!=q[yy]).mean()+(r[~yy]!=q[~yy]).mean())),
            "m1_available":int((available&(when>=int(np.datetime64("2017","s").astype(int)))).sum()),
            "witness_direction_differences":int(np.sum(q!=(pp["turned"]>threshold)))}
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

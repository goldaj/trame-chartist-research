"""PERMUTONE: repeated ordinal motifs in disjoint three-hour patches."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.s3r_exotic.dr8 import H1,SOURCE,read,files,month,confusion,ba
from research.s3r_exotic.orbit import ridge
from research.s3r_d1.compass_d1 import daily,cohort,encode as original,DAY,END
from research.s3r_d1.quarter import check as check_base

from research.s3r_d1 import twin as base_twin

PROTOCOL="f4e9b87d518c0c076e47163a731d88c878a56083"
CONTROLS=("additive","rotated","independent")


from itertools import permutations
LOOKUP=np.full(27,-1)
WEIGHT=np.array([9,3,1])
for k,p in enumerate(permutations(range(3))):
    LOOKUP[np.array(p)@WEIGHT]=k


def tokens(r):
    w=np.lib.stride_tricks.sliding_window_view(r,3,axis=1)
    j=np.argsort(w,axis=2,kind="stable")
    z=LOOKUP[j@WEIGHT]
    tied=(np.diff(np.sort(w,axis=2),axis=2)==0).any(2)
    return np.where(tied,-1,z)


def counted(a,b):
    z=np.zeros((len(a),6,6))
    use=(a>=0)&(b>=0)
    row=np.broadcast_to(np.arange(len(a))[:,None],a.shape)
    np.add.at(z,(row[use],a[use],b[use]),1.)
    return z/a.shape[1]


def words(r):
    z=tokens(r)
    a,b=z[:,:-3],z[:,3:]
    v=counted(a,b)
    def diag(x):
        return np.diagonal(x,axis1=1,axis2=2)
    m=np.stack([(a==k).mean(1)*(b==k).mean(1) for k in range(6)],axis=1)
    return dict(permutone=diag(v),rich=v.reshape(len(a),36),independent=m,
                rotated=diag(counted(a,np.roll(b,5,axis=1))))


def arms(t,paths,ix):
    assert np.all(t[ix]-t[ix-1]==DAY)
    values=np.c_[paths[ix-1,-1],paths[ix]]
    return words(np.round(np.diff(np.log(values),axis=1),12))


def check():
    base_twin.check()
    q=np.tile(np.array([[0,1,2.]]),(1,8))
    assert np.unique(tokens(q)).size==3
    assert np.all(tokens(np.ones_like(q))==-1)
    a=np.array([[0,1,1,0]])
    v=counted(a,a)
    w=counted(a,np.roll(a,1,axis=1))
    np.testing.assert_array_equal(v.sum(1),w.sum(1))
    np.testing.assert_array_equal(v.sum(2),w.sum(2))
    assert np.trace(v[0])>np.trace(w[0])
    rng=np.random.default_rng(42)
    p=np.exp(rng.normal(size=(11,24))*.02)
    t=np.arange(11)*DAY
    ix=np.array([9])
    g=arms(t,p,ix)
    p[10]*=30
    for k,w in arms(t,p*7,ix).items():
        np.testing.assert_array_equal(g[k],w)
    try:
        arms(t+np.r_[np.zeros(9,dtype=int),DAY,DAY],p,ix)
    except AssertionError:
        pass
    else:
        raise AssertionError("gap accepted")


def report(t,y,prior,pred):
    months,inv=np.unique(month(t),return_inverse=True)
    draws=np.random.default_rng(20261206).integers(len(months),size=(2000,len(months)))
    score={}; boot={}
    for name,p in pred.items():
        cm=confusion(y,p,prior)
        blocks=np.array([cm[inv==i].sum(0) for i in range(len(months))])
        boot[name]=ba(blocks[draws].sum(1))
        score[name]=dict(ba=float(ba(cm.sum(0))),brier=float(np.mean((p-y)**2)),
                         ci95=np.quantile(boot[name],[.025,.975]).tolist())
    out=dict(n=len(y),scores=score)
    if len(months)==60:
        out["paired_month"]={k:dict(ci95=np.quantile(boot["permutone"]-boot[k],[.025,.975]).tolist(),
                                    lower_corrected=float(np.quantile(boot["permutone"]-boot[k],.05/3)))
                             for k in CONTROLS}
    return out


def run(folder,out):
    check()
    assert sha256(files(folder,"H1")[0].read_bytes()).hexdigest()==SOURCE
    ts,p,v=read("H1",folder)
    t,paths=daily(ts,p)
    vt,volume=daily(ts,v)
    np.testing.assert_array_equal(t,vt)
    ix=cohort(t)
    y=paths[ix+1,-1]>paths[ix,-1]
    when=t[ix+1]
    inp={k:v for k,v in base_twin.encode(t,paths,ix,volume).items() if k in ("additive","daily","compass")}
    extension=arms(t,paths,ix)
    for k,v in extension.items():
        inp[k]=np.column_stack((inp["additive"],v))
    all_preds={k:[] for k in ("constant",*inp)}
    all_t=[];all_y=[];all_prior=[];folds={}
    for year in range(2017,2022):
        a,b=[int(np.datetime64(str(v),"s").astype(int)) for v in (year,year+1)]
        train=when<a-20*DAY
        score=(when>=a)&(when<b)
        assert when[train].max()+20*DAY<when[score].min() and when[score].max()<END
        prior=float(y[train].mean())
        pp={"constant":np.full(score.sum(),prior)}
        for k,f in inp.items():
            pp[k]=ridge(f[train],f[score],y[train])
        # Each annual score is descriptive; only the pooled comparison bootstraps.
        folds[str(year)]={"n":int(score.sum()),"train_n":int(train.sum()),"prior":prior,
            "last_training_label":int(when[train].max()),
            "scores":{k:dict(ba=float(ba(confusion(y[score],p,prior).sum(0))),brier=float(np.mean((p-y[score])**2)))
                      for k,p in pp.items()}}
        all_t.append(when[score]);all_y.append(y[score]);all_prior.append(np.full(score.sum(),prior))
        for k,p in pp.items():
            all_preds[k].append(p)
    when,y,p0=map(np.concatenate,(all_t,all_y,all_prior))
    pp={k:np.concatenate(p) for k,p in all_preds.items()}
    assert len(when)==1826
    from research.s3r_d1.anchormark_d1 import record
    frozen,_=record(Path("."),38)
    for k,v in (("t",when),("y",y),("prior",p0),("additive",pp["additive"])):
        np.testing.assert_array_equal(v,frozen[k])
    joined=report(when,y,p0,pp)
    joined["flips"]={k:int(np.count_nonzero((v>p0)!=(pp["additive"]>p0))) for k,v in pp.items()}
    wins={k:sum(f["scores"]["permutone"]["ba"]>f["scores"][k]["ba"] for f in folds.values())
          for k in CONTROLS}
    c=(pp["permutone"]>p0)!=(pp["additive"]>p0)
    joined["absolute_delta_bound"]=float(.5*(c[y].mean()+c[~y].mean()))
    joined["years_positive"]=wins
    joined["passes"]=bool(min(wins.values())>=4 and all(v["lower_corrected"]>0 for v in joined["paired_month"].values()))
    proof={"t":when,"y":y,"prior":p0,**pp}
    h=sha256()
    for k,v in proof.items():
        h.update(k.encode());h.update(v.tobytes())
    metrics=dict(protocol=PROTOCOL,source_sha256=SOURCE,numpy=np.__version__,added_fields={"permutone":6,"rich":36,"independent":6,"rotated":6},folds=folds,pooled=joined,
                 implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
                 predictions_content_sha256=h.hexdigest())
    out.mkdir(parents=True,exist_ok=True)
    np.savez_compressed(out/"private_predictions.npz",**proof)
    (out/"metrics.json").write_text(json.dumps(metrics,indent=2,sort_keys=True)+"\n")
    print(json.dumps(joined,sort_keys=True))


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--data",type=Path,default=Path("input"))
    p.add_argument("--out",type=Path,required=True)
    cli=p.parse_args()
    run(cli.data,cli.out)

"""BACKSTITCH: crossing trajectories across three completed days."""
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

PROTOCOL="21980ad84e70b5071b83441a6802e6b6ef69b12e"
CONTROLS=("additive","rotated","shuffled")


def glyph(r):
    s=np.abs(r).sum(2,keepdims=True)
    path=np.cumsum(np.divide(r,s,out=np.zeros_like(r),where=s>0.),axis=2)
    order=np.sign(np.round(path[:,2:]-path[:,:2],12))
    w=np.diff(order,axis=2)/2.
    return np.c_[w.mean(2),(w[:,0]*w[:,1]).mean(1),(order[:,0]*order[:,1]).mean(1)]


def arms(t,paths,ix):
    assert np.all(t[ix[:,None]+np.arange(-3,1)]==t[ix,None]+np.arange(-3,1)*DAY)
    values=np.c_[paths[ix-3,-1],paths[ix[:,None]+np.arange(-2,1)].reshape(len(ix),72)]
    r=np.round(np.diff(np.log(values),axis=1),12).reshape(len(ix),3,24)
    rotated=r.copy()
    rotated[:,:2]=np.roll(r[:,:2],6,axis=2)
    shuffle=r.copy()
    shuffle[:,:2]=r[:,:2,np.random.default_rng(20261207).permutation(24)]
    for v in rotated,shuffle:
        np.testing.assert_array_equal(np.sort(v,axis=2),np.sort(r,axis=2))
    return dict(backstitch=glyph(r),rotated=glyph(rotated),shuffled=glyph(shuffle))


def check():
    base_twin.check()
    q=np.zeros((1,3,24))
    q[0,:2,:3]=[1.,-2.,1.]
    b=q.copy()
    b[0,1,[1,2]]=b[0,1,[2,1]]
    np.testing.assert_array_equal(np.sort(b,axis=2),np.sort(q,axis=2))
    np.testing.assert_array_equal(q.sum(2),b.sum(2))
    assert glyph(q)[0,2]>glyph(b)[0,2]
    np.testing.assert_array_equal(glyph(q*13),glyph(q))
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
        out["paired_month"]={k:dict(ci95=np.quantile(boot["backstitch"]-boot[k],[.025,.975]).tolist(),
                                    lower_corrected=float(np.quantile(boot["backstitch"]-boot[k],.05/3)))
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
    wins={k:sum(f["scores"]["backstitch"]["ba"]>f["scores"][k]["ba"] for f in folds.values())
          for k in CONTROLS}
    c=(pp["backstitch"]>p0)!=(pp["additive"]>p0)
    joined["absolute_delta_bound"]=float(.5*(c[y].mean()+c[~y].mean()))
    joined["years_positive"]=wins
    joined["passes"]=bool(min(wins.values())>=4 and all(v["lower_corrected"]>0 for v in joined["paired_month"].values()))
    proof={"t":when,"y":y,"prior":p0,**pp}
    h=sha256()
    for k,v in proof.items():
        h.update(k.encode());h.update(v.tobytes())
    metrics=dict(protocol=PROTOCOL,source_sha256=SOURCE,numpy=np.__version__,added_fields=4,folds=folds,pooled=joined,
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

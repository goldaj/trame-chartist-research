"""LATTICE: low-rank contextual interaction token compression."""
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

PROTOCOL="0a1a689e072ac7dda8da62e01e82331b916e3a5d"
CONTROLS=("additive","crosscut")


def align(t):
    want=t-7*DAY
    pos=np.minimum(np.searchsorted(t,want),len(t)-1)
    return pos,t[pos]==want


def designs(train,x,past,valid):
    mean=train.mean(0)
    scale=np.maximum(1.,train.std(0))
    u=(x-mean)/scale
    v=(past-mean)/scale
    a,b=np.triu_indices(x.shape[1],1)
    same=np.where(valid[:,None],u[:,a]*u[:,b],0.)
    lag=np.where(valid[:,None],.5*(u[:,a]*v[:,b]+v[:,a]*u[:,b]),0.)
    short=np.c_[x,u*u]
    return {"crosscut":np.c_[short,same],"turned":np.c_[short,lag],"linear":short}


def reduce(x,y):
    # First 14 are the original token and stay intact.
    a,b=x[:,14:],y[:,14:]
    mean=a.mean(0)
    z=a-mean;v=b-mean
    c=z.T@z
    vals,axes=np.linalg.eigh(c)
    axes=axes[:,::-1]
    random=np.linalg.qr(np.random.default_rng(20261206).normal(size=(a.shape[1],32)))[0]
    ratio={}
    output={}
    for width in (8,32):
        for k,r in (("lattice",axes),("random",random)):
            q=r[:,:width]
            name=f"{k}{width}"
            out=z@q
            output[name]=(np.c_[x[:,:14],out],np.c_[y[:,:14],v@q])
            ratio[name]=float((out**2).sum()/np.trace(c)) if np.trace(c)>0 else 0.
    return output,ratio


def check():
    base_twin.check()
    v=np.zeros((20,119))
    v[:,16:18]=np.arange(20)[:,None]*np.array([[1.,-2.]])
    q,r=reduce(v[:15],v[15:])
    assert np.isclose(r["lattice8"],1.) and r["random8"]<.4
    np.testing.assert_array_equal(q["lattice8"][0][:,:14],v[:15,:14])
    v[15:]*=30
    q1,r1=reduce(v[:15],v[15:])
    assert r==r1
    for k in q:
        np.testing.assert_array_equal(q[k][0],q1[k][0])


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
    paired={}
    for w in (8,32):
        k=f"lattice{w}"
        for c in ("additive","crosscut",f"random{w}"):
            d=boot[k]-boot[c]
            paired[f"{k}/{c}"]=dict(ci95=np.quantile(d,[.025,.975]).tolist(),lower_corrected=float(np.quantile(d,.05/6)))
    out["paired_month"]=paired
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
    data=base_twin.encode(t,paths,ix,volume)
    inp={k:data[k] for k in ("additive","daily","compass")}
    pos,ok=align(when)
    xx=inp["additive"]
    availability=int(inp["additive"][when>=int(np.datetime64("2017","s").astype(int)),-1].sum())
    all_preds={k:[] for k in ("constant",*inp,"crosscut","lattice8","random8","lattice32","random32")}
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
        train_d=designs(xx[train],xx[train],xx[pos[train]],ok[train])
        eval_d=designs(xx[train],xx[score],xx[pos[score]],ok[score])
        packed,ratio=reduce(train_d["crosscut"],eval_d["crosscut"])
        pp["crosscut"]=ridge(train_d["crosscut"],eval_d["crosscut"],y[train])
        pp.update({k:ridge(u,v,y[train]) for k,(u,v) in packed.items()})
        ranks={k:int(np.linalg.matrix_rank(u-u.mean(0))) for k,(u,v) in packed.items()}
        # Each annual score is descriptive; only the pooled comparison bootstraps.
        folds[str(year)]={"n":int(score.sum()),"train_n":int(train.sum()),"prior":prior,
            "last_training_label":int(when[train].max()),"effective_train_rank":ranks,"variance_preserved":ratio,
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
    prev,_=record(Path("."),96)
    np.testing.assert_array_equal(pp["crosscut"],prev["crosscut"])
    joined=report(when,y,p0,pp)
    flips={k:(v>p0)!=(pp["additive"]>p0) for k,v in pp.items()}
    joined["flips"]={k:int(v.sum()) for k,v in flips.items()}
    joined["mass"]={k:float(.5*(v[y].mean()+v[~y].mean())) for k,v in flips.items()}
    for key,value in joined["paired_month"].items():
        k,c=key.split("/")
        value["years_won"]=sum(f["scores"][k]["ba"]>f["scores"][c]["ba"] for f in folds.values())
    joined["passes"]={f"lattice{w}":all(v["years_won"]>=4 and v["lower_corrected"]>0 for k,v in joined["paired_month"].items() if k.startswith(f"lattice{w}/")) for w in (8,32)}
    proof={"t":when,"y":y,"prior":p0,**pp}
    h=sha256()
    for k,v in proof.items():
        h.update(k.encode());h.update(v.tobytes())
    metrics=dict(protocol=PROTOCOL,source_sha256=SOURCE,numpy=np.__version__,available=availability,folds=folds,pooled=joined,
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

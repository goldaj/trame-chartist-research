"""TESSELLA-D1: conditional training ranks."""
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

PROTOCOL="8d8af677b395d07aaab9ad3909b6cc58d55342df"
CONTROLS=("additive","pooled","raw")


RET=np.arange(13)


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


def data(t,path,ix,vol):
    f=base_twin.encode(t,path,ix,vol)
    q=path[ix[:,None]+np.arange(-20,1),-1]
    v=np.abs(np.diff(np.log(q),axis=1)).mean(1)
    return {k:f[k] for k in ("daily","compass","additive")},v


def check():
    base_twin.check()
    v=np.arange(9)
    ref=np.tile(np.r_[-4.,-3.,-2.,0.,0.,0.,2.,3.,4.][:,None],(1,14))
    z=np.zeros((3,14))
    w=np.array([0.,4.,8.])
    f,g=design(ref,z,v,w)
    np.testing.assert_array_equal(f["tessella"][-3:,0],[2.,0.,-2.])
    np.testing.assert_array_equal(f["pooled"][-3:,0],0.)
    q,_=design(ref,z[:1],v,w[:1])
    for k in f:
        np.testing.assert_array_equal(q[k][-1],f[k][-3])
    np.testing.assert_array_equal(ranks(z,z),0.)
    t=np.arange(26)*DAY
    p=100*np.exp(np.cumsum(np.sin(np.arange(26*24)*.22)*.01)).reshape(26,24)
    vol=3.+np.cos(np.arange(26*24)*.19).reshape(26,24)
    ix=np.array([22])
    a=data(t,p,ix,vol)
    p[23:]*=30.
    vol[23:]*=200.
    b=data(t,p,ix,vol)
    np.testing.assert_array_equal(a[1],b[1])
    for k in a[0]:
        np.testing.assert_array_equal(a[0][k],b[0][k])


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
        out["paired_month"]={k:dict(ci95=np.quantile(boot["tessella"]-boot[k],[.025,.975]).tolist(),
                                    lower_corrected=float(np.quantile(boot["tessella"]-boot[k],.05/3)))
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
    inp,volat=data(t,paths,ix,volume)
    availability=int(inp["additive"][when>=int(np.datetime64("2017","s").astype(int)),-1].sum())
    all_preds={k:[] for k in ("constant",*inp,"tessella","pooled","raw")}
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
        x=inp["additive"]
        arms,counts=design(x[train],x[score],volat[train],volat[score])
        m=int(train.sum())
        pp.update({k:ridge(f[:m],f[m:],y[train]) for k,f in arms.items()})
        # Each annual score is descriptive; only the pooled comparison bootstraps.
        folds[str(year)]={"regime_counts":counts.tolist(),"n":int(score.sum()),"train_n":int(train.sum()),"prior":prior,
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
    wins={k:sum(f["scores"]["tessella"]["ba"]>f["scores"][k]["ba"] for f in folds.values())
          for k in CONTROLS}
    c=(pp["tessella"]>p0)!=(pp["additive"]>p0)
    joined["absolute_delta_bound"]=float(.5*(c[y].mean()+c[~y].mean()))
    joined["years_positive"]=wins
    joined["passes"]=bool(min(wins.values())>=4 and all(v["lower_corrected"]>0 for v in joined["paired_month"].values()))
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

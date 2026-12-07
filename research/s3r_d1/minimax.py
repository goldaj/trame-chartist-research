"""MINIMAX: learn training-period weights from excess squared error."""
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

PROTOCOL="b5eae2571f8c7786420440623bfb091a945f47bc"
CONTROLS=("additive","equal","recent")


def arms(x,z,y):
    bins=np.array_split(np.arange(len(y)),4)
    shape=np.maximum(1,x.std(0))
    mean=x.mean(0)
    a=np.c_[np.ones(len(x)),(x-mean)/shape]
    b=np.c_[np.ones(len(z)),(z-mean)/shape]
    h=np.array([a[q].T@a[q]/len(q) for q in bins])
    u=np.array([a[q].T@y[q]/len(q) for q in bins])
    reg=np.diag(np.r_[0.,np.full(x.shape[1],.1)])
    null=(y-y.mean())**2
    def coeff(w):
        return np.linalg.solve(np.einsum("i,ijk->jk",w,h)+reg,w@u)
    def risk(c):
        return np.array([(((np.clip(a[q]@c,0,1)-y[q])**2)-null[q]).mean() for q in bins])
    w=np.full(4,.25)
    for _ in range(12):
        c=coeff(w)
        loss=100*risk(c)
        soft=np.exp(loss-loss.max())
        w=.5*w+.5*soft/soft.sum()
    modes={"minimax":w,"equal":np.full(4,.25),"recent":np.array([.1,.2,.3,.4])}
    c={k:coeff(q) for k,q in modes.items()}
    return {k:np.clip(b@v,0.,1.) for k,v in c.items()},w,{k:risk(v) for k,v in c.items()}


def check():
    base_twin.check()
    q=np.tile(np.array([[-1.],[1.]]),(40,1))
    y=np.tile([0.,1.],40)
    p,w,_=arms(q,q,y)
    np.testing.assert_array_equal(w,.25)
    np.testing.assert_allclose(p["equal"],p["minimax"],atol=1e-14)
    y[-20:]=1-y[-20:]
    p,w,_=arms(q,q[:2],y)
    assert w[-1]>.25
    t=np.arange(26)*DAY
    p=100*np.exp(np.cumsum(np.sin(np.arange(26*24)*.22)*.01)).reshape(26,24)
    vol=3.+np.cos(np.arange(26*24)*.19).reshape(26,24)
    ix=np.array([22])
    a=base_twin.encode(t,p,ix,vol)["additive"]
    p[23:]*=30.
    vol[23:]*=200.
    np.testing.assert_array_equal(a,base_twin.encode(t,p,ix,vol)["additive"])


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
        out["paired_month"]={k:dict(ci95=np.quantile(boot["minimax"]-boot[k],[.025,.975]).tolist(),
                                    lower_corrected=float(np.quantile(boot["minimax"]-boot[k],.05/3)))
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
    availability=int(inp["additive"][when>=int(np.datetime64("2017","s").astype(int)),-1].sum())
    all_preds={k:[] for k in ("constant",*inp,"minimax","equal","recent")}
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
        rob,w,rr=arms(x[train],x[score],y[train])
        pp.update(rob)
        # Each annual score is descriptive; only the pooled comparison bootstraps.
        folds[str(year)]={"robust_weights":w.tolist(),"risk_by_group":{k:v.tolist() for k,v in rr.items()},"n":int(score.sum()),"train_n":int(train.sum()),"prior":prior,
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
    wins={k:sum(f["scores"]["minimax"]["ba"]>f["scores"][k]["ba"] for f in folds.values())
          for k in CONTROLS}
    c=(pp["minimax"]>p0)!=(pp["additive"]>p0)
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

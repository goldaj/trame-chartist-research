"""COMPASS-D1: aligned and shuffled intraday ranks for next UTC day."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.s3r_exotic.dr8 import H1,SOURCE,read,files,month,confusion,ba
from research.s3r_exotic.orbit import ridge

PROTOCOL="7f9e2ad758b34728ea8cf5e4907ec2c33600fff4"
DAY=24*H1
END=int(np.datetime64("2022-01-01","s").astype(int))
PERM=np.r_[0,np.random.default_rng(20261206).permutation(np.arange(1,23)),23]


def daily(ts,p):
    expected=ts[ts%DAY==0,None]+np.arange(24)*H1
    pos=np.minimum(np.searchsorted(ts,expected),len(ts)-1)
    valid=np.all(ts[pos]==expected,axis=1)
    return expected[valid,0]+DAY,p[pos[valid]]


def cohort(t):
    i=np.arange(20,len(t)-1)
    valid=(t[i+1]<END)&np.all(t[i[:,None]+np.arange(-20,2)] ==
                              t[i,None]+DAY*np.arange(-20,2),axis=1)
    return i[valid]


def encode(t,path,i):
    c=path[:,-1]
    d=np.column_stack([.5*np.sign(c[i,None]-c[i[:,None]-np.arange(1,w+1)]).mean(1)
                       for w in (1,5,10,20)])
    cycle=2*np.pi*((t[i]//DAY+3)%7)/7
    rich=np.c_[d,np.sin(cycle),np.cos(cycle)]
    def intra(p):
        return np.column_stack([.5*np.sign(p[:,-1:]-p[:,-w-1:-1]).mean(1) for w in (3,6,12,23)])
    return {"daily":d,"weekday":rich,"compass":np.c_[rich,intra(path[i])],
            "shuffled":np.c_[rich,intra(path[i][:,PERM])]}


def check():
    ts=np.arange(26*24)*H1
    p=100+np.sin(np.arange(len(ts))*.2)+np.arange(len(ts))*.0001
    t,paths=daily(ts,p)
    np.testing.assert_array_equal(t,np.arange(1,27)*DAY)
    np.testing.assert_array_equal(cohort(t),np.arange(20,25))
    q=encode(t,paths,np.array([22]))
    z=encode(t,paths*30,np.array([22]))
    for k in q:
        np.testing.assert_array_equal(q[k],z[k])
    p[23*24:]*=30
    t,paths=daily(ts,p)
    z=encode(t,paths,np.array([22]))
    for k in q:
        np.testing.assert_array_equal(q[k],z[k])
    keep=np.arange(len(ts))!=24*22+5
    tm,pm=daily(ts[keep],p[keep])
    assert len(pm)==25 and 23*DAY not in tm
    assert (tm[cohort(tm)]<22*DAY).all()
    z=paths[22,PERM]
    np.testing.assert_array_equal(z[[0,23]],paths[22,[0,23]])
    np.testing.assert_array_equal(np.sort(z),np.sort(paths[22]))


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
        out["paired_month"]={k:dict(ci95=np.quantile(boot["compass"]-boot[k],[.025,.975]).tolist(),
                                    lower_corrected=float(np.quantile(boot["compass"]-boot[k],.025)))
                             for k in ("weekday","shuffled")}
    return out


def run(folder,out):
    check()
    assert sha256(files(folder,"H1")[0].read_bytes()).hexdigest()==SOURCE
    t,paths=daily(*read("H1",folder)[:2])
    ix=cohort(t)
    y=paths[ix+1,-1]>paths[ix,-1]
    when=t[ix+1]
    inp=encode(t,paths,ix)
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
    joined=report(when,y,p0,pp)
    wins={k:sum(f["scores"]["compass"]["ba"]>f["scores"][k]["ba"] for f in folds.values())
          for k in ("weekday","shuffled")}
    joined["years_positive"]=wins
    joined["passes"]=bool(min(wins.values())>=4 and all(v["lower_corrected"]>0 for v in joined["paired_month"].values()))
    proof={"t":when,"y":y,"prior":p0,**pp}
    h=sha256()
    for k,v in proof.items():
        h.update(k.encode());h.update(v.tobytes())
    metrics=dict(protocol=PROTOCOL,source_sha256=SOURCE,numpy=np.__version__,folds=folds,pooled=joined,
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

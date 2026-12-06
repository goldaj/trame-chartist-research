"""GAPDAY: native hourly opening gaps in a completed UTC day."""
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

from datetime import datetime
import csv
import gzip

PROTOCOL="347b3b0a099cd05297fec487af9551b20e51b82a"
CONTROLS=("additive","unsigned","turned")


def opens(folder,ts):
    stamps=[]; out=[]
    for p in files(folder,"H1"):
        with gzip.open(p,"rt",encoding="utf-8",newline="") as stream:
            rdr=csv.reader(stream)
            assert next(rdr)[:6]==["datetime_utc","open","high","low","close","volume"]
            for row in rdr:
                if row[0][:4]>="2022":
                    break
                stamps.append(int(datetime.fromisoformat(row[0]).timestamp()))
                out.append(float(row[1]))
    np.testing.assert_array_equal(stamps,ts)
    return np.array(out)


def token(g,b,unsigned=False):
    a=np.abs(g)
    vol=a.sum(1)
    tot=vol+np.abs(b).sum(1)
    num=vol if unsigned else g.sum(1)
    comp=(a*(g*b<0.)).sum(1)
    z=np.zeros(len(g))
    return np.c_[np.divide(num,tot,out=z.copy(),where=tot>0.),np.divide(comp,vol,out=z,where=vol>0.)]


def features(op,cl,prior):
    ok=(np.isfinite(op)&np.isfinite(cl)&(op>0.)&(cl>0.)).all(1)&np.isfinite(prior)&(prior>0.)
    last=np.c_[prior,cl[:,:-1]]
    g,b=(np.log(np.where(ok[:,None],x,1.)) for x in (op,last))
    end=np.log(np.where(ok[:,None],cl,1.))
    gap=g-b
    body=end-g
    np.testing.assert_allclose(gap+body,end-b,rtol=0.,atol=1e-14)
    out={k:[] for k in ("gapday","unsigned","turned")}
    for w in (6,24):
        q,p=gap[:,-w:],body[:,-w:]
        out["gapday"].append(token(q,p))
        out["unsigned"].append(token(q,p,unsigned=True))
        out["turned"].append(token(np.roll(q,w//2,axis=1),p))
    out["lean"]=out["gapday"][:1]
    return {k:np.c_[np.concatenate(v,axis=1),ok] for k,v in out.items()}


def encode(t,path,ix,vol,op):
    data=base_twin.encode(t,path,ix,vol)
    add=data["additive"]
    return {k:data[k] for k in ("daily","compass","additive")}|{
        k:np.c_[add,x] for k,x in features(op[ix],path[ix],path[ix-1,-1]).items()}


def check():
    base_twin.check()
    g,b=(np.array([x]) for x in ([1.,-2.,0.],[-1.,-1.,1.]))
    np.testing.assert_allclose(token(g,b),[[-1/6,1/3]])
    z=np.ones((1,24))
    bad=z.copy(); bad[0,-1]=0.
    assert all(not x.any() for x in features(bad,z,np.ones(1)).values())
    t=np.arange(26)*DAY
    p=100*np.exp(np.cumsum(np.sin(np.arange(26*24)*.22)*.01)).reshape(26,24)
    op=p*np.exp(.003*np.cos(np.arange(p.size)*.12)).reshape(p.shape)
    vol=3.+np.cos(np.arange(26*24)*.19).reshape(26,24)
    i=np.array([22])
    a=encode(t,p,i,vol,op)
    z=p*7
    z[23:]*=30.
    v=op*7
    v[23:]*=5.
    for k,b in encode(t,z,i,vol*9,v).items():
        np.testing.assert_allclose(a[k],b,atol=1e-12)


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
        out["paired_month"]={k:dict(ci95=np.quantile(boot["gapday"]-boot[k],[.025,.975]).tolist(),
                                    lower_corrected=float(np.quantile(boot["gapday"]-boot[k],.05/3)))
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
    ot,op=daily(ts,opens(folder,ts))
    np.testing.assert_array_equal(t,ot)
    inp=encode(t,paths,ix,volume,op)
    availability=int(inp["gapday"][when>=int(np.datetime64("2017","s").astype(int)),-1].sum())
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
    wins={k:sum(f["scores"]["gapday"]["ba"]>f["scores"][k]["ba"] for f in folds.values())
          for k in CONTROLS}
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

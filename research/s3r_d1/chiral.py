"""CHIRAL: order and sign-odd weighted price-return differences."""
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

PROTOCOL="bc3a2c7dde532a94eec86dbf219641d3df463e29"
CONTROLS=("additive","turned","halves")


def tokens(returns):
    i,j=np.triu_indices(returns.shape[1],1)
    a,b=returns[:,i],returns[:,j]
    aa,bb=np.abs(a),np.abs(b)
    den=aa+bb
    ratio=np.divide(bb-aa,den,where=den>0,out=np.zeros_like(den))
    v=ratio*np.sign(a+b)
    prod=np.sign(a)*np.sign(b)
    slope=np.divide(b-a,den,where=den>0,out=np.zeros_like(den))
    np.testing.assert_allclose(np.where(prod>0,v,0),np.where(prod>0,slope,0),atol=1e-14)
    np.testing.assert_allclose(np.where(prod<0,v,0),np.where(prod<0,np.sign(b)*np.abs(ratio),0),atol=1e-14)
    return np.c_[(v*(prod>0)).mean(1),(v*(prod<0)).mean(1)]


def encode(t,path,ix,vol):
    data=base_twin.encode(t,path,ix,vol)
    add=data["additive"]
    z=np.log(path)
    r=np.round(1e4*np.diff(np.c_[z[ix-1,-1:],z[ix]],axis=1),10)
    words={k:[] for k in ("chiral","turned","halves")}
    rng=np.random.default_rng(20261206)
    for n in (12,24):
        rr=r[:,-n:]
        words["chiral"].append(tokens(rr))
        words["turned"].append(tokens(rr[:,rng.permutation(n)]))
        m=n//2
        q=np.sign(rr)
        v=np.abs(rr).sum(1)
        net=np.divide(rr[:,m:].sum(1)-rr[:,:m].sum(1),v,where=v>0,out=np.zeros_like(v))
        words["halves"].append(np.c_[q[:,m:].mean(1)-q[:,:m].mean(1),net])
    return {k:data[k] for k in ("daily","compass","additive")}|{k:np.column_stack([add,*v]) for k,v in words.items()}


def check():
    base_twin.check()
    u=np.array([[1.,-2.,3.,5.,-1.,-4.]])
    f=tokens(u)
    assert np.abs(f).sum()>0
    np.testing.assert_allclose(tokens(u[:,::-1]),-f,atol=1e-15)
    np.testing.assert_allclose(tokens(-u),-f,atol=1e-15)
    np.testing.assert_allclose(tokens(-u[:,::-1]),f,atol=1e-15)
    t=np.arange(26)*DAY
    p=100*np.exp(np.cumsum(np.sin(np.arange(26*24)*.22)*.01)).reshape(26,24)
    vol=3.+np.cos(np.arange(26*24)*.19).reshape(26,24)
    i=np.array([22])
    a=encode(t,p,i,vol)
    z=p*7
    z[23:]*=30.
    g=encode(t,z,i,vol*9)
    for k,b in g.items():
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
        out["paired_month"]={k:dict(ci95=np.quantile(boot["chiral"]-boot[k],[.025,.975]).tolist(),
                                    lower_corrected=float(np.quantile(boot["chiral"]-boot[k],.05/3)))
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
    inp=encode(t,paths,ix,volume)
    availability=int(inp["additive"][when>=int(np.datetime64("2017","s").astype(int)),-1].sum())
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
    from research.s3r_d1.anchormark_d1 import record
    ref,up=record(Path("."),38)
    for a,b in [(when,ref["t"]),(y,ref["y"]),(p0,ref["prior"]),(pp["additive"],ref["additive"])]:
        np.testing.assert_array_equal(a,b)
    joined=report(when,y,p0,pp)
    wins={k:sum(f["scores"]["chiral"]["ba"]>f["scores"][k]["ba"] for f in folds.values())
          for k in CONTROLS}
    joined["years_positive"]=wins
    joined["passes"]=bool(min(wins.values())>=4 and all(v["lower_corrected"]>0 for v in joined["paired_month"].values()))
    proof={"t":when,"y":y,"prior":p0,**pp}
    h=sha256()
    for k,v in proof.items():
        h.update(k.encode());h.update(v.tobytes())
    metrics=dict(protocol=PROTOCOL,source_sha256=SOURCE,numpy=np.__version__,available=availability,folds=folds,pooled=joined,twin_content_sha256=up,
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

"""LEXICON: nested TRAIN-only dictionaries with count-aware shrinkage."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.s3r_exotic.dr8 import H1,SOURCE,read,files,month,confusion,ba
from research.s3r_exotic.orbit import ridge
from research.s3r_d1.compass_d1 import daily,cohort,encode as original,DAY,END
from research.s3r_d1.quarter import check as check_base

from research.s3r_d1 import twin as original_twin



PROTOCOL="cf08db85e2f396ba71e04eafc9e4e0013c517f3c"
CONTROLS=("additive","lex64","lex8","null512")


def codes(x,fit):
    cut=np.quantile(x[fit],np.arange(1,8)/8.,axis=0)
    return (x[:,None,:]>=cut[None,:,:]).sum(1)


def label(digits,k):
    return digits@np.array([k*k,k,1])


def dictionary(d,ok,y,train,score,rotate=False):
    idx=train&ok
    y0=y.copy()
    if rotate:
        y0[train]=np.roll(y[train],31)
    prior=float(y[train].mean())
    result={}
    use={}
    post=None
    for k in (2,4,8):
        h=label(d//(8//k),k)
        c=np.bincount(h[idx],minlength=k**3)
        w=np.bincount(h[idx],weights=y0[idx],minlength=k**3)
        if post is None:
            parent=np.full(k**3,prior)
        else:
            axes=np.array(np.unravel_index(np.arange(k**3),(k,k,k))).T
            parent=post[label(axes//2,k//2)]
        post=(w+8.*parent)/(c+8.)
        a=h[score]
        avail=ok[score]
        cs=c[a]
        result["lex"+str(k**3)]=np.where(avail,post[a],prior)
        use[str(k**3)]={"train_observed":int((c>0).sum()),
            "score_observed":int(np.unique(a[avail]).size),
            "unavailable":int((~avail).sum()),
            "train_count_buckets_score":{name:int((mask&avail).sum()) for name,mask in
                                        zip(("0","1","2-4","5+"),(cs==0,cs==1,(cs>=2)&(cs<=4),cs>=5))}}
    return result,use


def predictions(x,ok,y,train,score):
    d=codes(x,train&ok)
    f,u=dictionary(d,ok,y,train,score)
    g,_=dictionary(d,ok,y,train,score,True)
    return {**f,"null512":g["lex512"]},u


def check():
    original_twin.check()
    v=np.tile(np.r_[0.,0.,0.,1.,2.,3.,5.,8.][:,None],(1,3))
    train=np.arange(len(v))<7
    score=~train
    ok=np.ones(len(v),dtype=bool)
    d=codes(v,train)
    assert np.all(d[0]==2) and np.all(d[-1]==7)
    np.testing.assert_array_equal(d//4,(d//2)//2)
    y=np.array([1,1,0,1,0,0,1,0],dtype=bool)
    f,q=dictionary(d,ok,y,train,score)
    assert q["512"]["train_count_buckets_score"]["5+"]==0
    z=np.r_[np.zeros((4,3),dtype=int),np.array([[2,2,2]])]
    a=np.arange(5)<4
    x=np.array([1,1,1,0,1],dtype=bool)
    ok2=np.ones(5,dtype=bool)
    p,u=dictionary(z,ok2,x,a,~a)
    assert u["512"]["train_count_buckets_score"]["0"]==1
    np.testing.assert_array_equal(p["lex512"],p["lex64"])
    changed=y.copy();changed[-1]=True
    v2=v.copy();v2[-1]*=17
    f2,_=predictions(v2,ok,changed,train,score)
    f1,_=predictions(v,ok,y,train,score)
    for k in f1:
        np.testing.assert_array_equal(f1[k],f2[k])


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
        out["paired_month"]={k:dict(ci95=np.quantile(boot["lex512"]-boot[k],[.025,.975]).tolist(),
                                    lower_corrected=float(np.quantile(boot["lex512"]-boot[k],.05/4)))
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
    raw=original_twin.encode(t,paths,ix,volume)
    add=raw["additive"]
    features=add[:,-4:-1]
    ok=add[:,-1].astype(bool)
    inp={"daily":raw["daily"],"compass":raw["compass"],"additive":add,
         "linear":features}
    availability=int(inp["additive"][when>=int(np.datetime64("2017","s").astype(int)),-1].sum())
    all_preds={k:[] for k in ("constant",*inp,"lex8","lex64","lex512","null512")}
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
        tab,occupancy=predictions(features,ok,y,train,score)
        pp.update(tab)
        # Each annual score is descriptive; only the pooled comparison bootstraps.
        folds[str(year)]={"n":int(score.sum()),"train_n":int(train.sum()),"prior":prior,
            "last_training_label":int(when[train].max()),"occupancy":occupancy,
            "scores":{k:dict(ba=float(ba(confusion(y[score],p,prior).sum(0))),brier=float(np.mean((p-y[score])**2)))
                      for k,p in pp.items()}}
        all_t.append(when[score]);all_y.append(y[score]);all_prior.append(np.full(score.sum(),prior))
        for k,p in pp.items():
            all_preds[k].append(p)
    when,y,p0=map(np.concatenate,(all_t,all_y,all_prior))
    pp={k:np.concatenate(p) for k,p in all_preds.items()}
    joined=report(when,y,p0,pp)
    wins={k:sum(f["scores"]["lex512"]["ba"]>f["scores"][k]["ba"] for f in folds.values())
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

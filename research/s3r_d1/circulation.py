"""CIRCULATION: oriented cycles of four price-return states."""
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

PROTOCOL="35d1be0084b8daa2b9457eaea4dd782d95750ad0"
CONTROLS=("additive","scrambled","unsigned","closed")


def transition(z):
    n,w=z.shape
    f=np.zeros((n,4,4),dtype=int)
    a,b=z[:,:-1],z[:,1:]
    valid=(a>=0)&(b>=0)
    rows=np.broadcast_to(np.arange(n)[:,None],a.shape)
    np.add.at(f,(rows[valid],a[valid],b[valid]),1)
    return f


def curl(f,w,orient=True):
    j=f-f.swapaxes(1,2) if orient else f+f.swapaxes(1,2)
    return np.column_stack([j[:,0,i]+j[:,i,k]+j[:,k,0] for i,k in ((1,2),(1,3),(2,3))])/(w-1)


def words(r):
    rng=np.random.default_rng(20261206)
    out={k:[] for k in ("circulation","scrambled","unsigned","closed")}
    flag=[]
    for w in (24,72):
        u=r[:,-w:]
        mag=np.abs(u)
        z=2*(u>0).astype(int)+(mag>np.median(mag,axis=1,keepdims=True))
        z[u==0]=-1
        g=transition(z)
        h=g.copy()
        ok=(z[:,0]>=0)&(z[:,-1]>=0)
        np.add.at(h,(np.flatnonzero(ok),z[ok,-1],z[ok,0]),1)
        vals={"circulation":curl(g,w),"scrambled":curl(transition(z[:,rng.permutation(w)]),w),
              "unsigned":curl(g,w,False),"closed":curl(h,w)}
        flag.append(np.any(vals["circulation"]!=vals["closed"],axis=1))
        for k,x in vals.items():
            out[k].append(x)
    return {k:np.column_stack(v) for k,v in out.items()},np.column_stack(flag)


def encode(t,path,ix,vol):
    data=base_twin.encode(t,path,ix,vol)
    add=data["additive"]
    z=np.log(path)
    p=z[ix[:,None]+np.arange(-2,1)].reshape(len(ix),72)
    r=np.round(1e4*np.diff(np.c_[z[ix-3,-1:],p],axis=1),10)
    features,flags=words(r)
    return {k:data[k] for k in ("daily","compass","additive")}|{
        k:np.c_[add,u] for k,u in features.items()},flags,features


def check():
    base_twin.check()
    u=np.array([[0,1,2,0],[0,2,1,0]])
    np.testing.assert_array_equal(np.sort(u[0]),np.sort(u[1]))
    a=curl(transition(u),4)
    assert a[0,0]>0
    np.testing.assert_array_equal(a[0],-a[1])
    np.testing.assert_array_equal(words(np.zeros((1,72)))[0]["circulation"],0.)
    t=np.arange(26)*DAY
    p=100*np.exp(np.cumsum(np.sin(np.arange(26*24)*.22)*.01)).reshape(26,24)
    vol=3.+np.cos(np.arange(26*24)*.19).reshape(26,24)
    i=np.array([22])
    a,_,_=encode(t,p,i,vol)
    z=p*7
    z[23:]*=30.
    g,_,_=encode(t,z,i,vol*9)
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
        out["paired_month"]={k:dict(ci95=np.quantile(boot["circulation"]-boot[k],[.025,.975]).tolist(),
                                    lower_corrected=float(np.quantile(boot["circulation"]-boot[k],.05/4)))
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
    inp,flags,fx=encode(t,paths,ix,volume)
    tr=when<int(np.datetime64("2017","s").astype(int))-20*DAY
    ranks={k:int(np.linalg.matrix_rank(z[tr]-z[tr].mean(0))) for k,z in fx.items()}
    monitor=when>=int(np.datetime64("2017","s").astype(int))
    v=flags[monitor]
    changed=[int(v[:,0].sum()),int(v[:,1].sum())]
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
    wins={k:sum(f["scores"]["circulation"]["ba"]>f["scores"][k]["ba"] for f in folds.values())
          for k in CONTROLS}
    joined["years_positive"]=wins
    joined["passes"]=bool(min(wins.values())>=4 and all(v["lower_corrected"]>0 for v in joined["paired_month"].values()))
    proof={"t":when,"y":y,"prior":p0,**pp}
    h=sha256()
    for k,v in proof.items():
        h.update(k.encode());h.update(v.tobytes())
    metrics=dict(protocol=PROTOCOL,source_sha256=SOURCE,numpy=np.__version__,available=availability,folds=folds,pooled=joined,closure_changes_24=changed[0],closure_changes_72=changed[1],effective_ranks=ranks,twin_content_sha256=up,
                 implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
                 predictions_content_sha256=h.hexdigest())
    out.mkdir(parents=True,exist_ok=True)
    np.savez_compressed(out/"private_predictions.npz",**proof)
    (out/"metrics.json").write_text(json.dumps(metrics,indent=2,sort_keys=True)+"\n")
    print(json.dumps(dict(metrics=joined,closure_changes_24=changed[0],closure_changes_72=changed[1],effective_ranks=ranks),sort_keys=True))


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--data",type=Path,default=Path("input"))
    p.add_argument("--out",type=Path,required=True)
    cli=p.parse_args()
    run(cli.data,cli.out)

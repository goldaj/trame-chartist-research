"""SHADOW: remove a regularized projection onto two earlier days."""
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

PROTOCOL="cd8144cffc607a95ece2d5d2bdb18ed6cb784d45"
CONTROLS=("additive","turned","raw")


def projection(a,prior):
    gram=prior@prior.swapaxes(1,2)
    d=(prior@a[:,:,None])[:,:,0]
    beta=np.linalg.solve(gram+.1*np.eye(2),d[:,:,None])
    v=(prior.swapaxes(1,2)@beta)[:,:,0]
    return a-v,d


def summaries(a):
    return np.c_[a.sum(1)/np.sqrt(24),a[:,-6:].sum(1)/np.sqrt(6)]


def encode(t,path,ix,vol):
    data=base_twin.encode(t,path,ix,vol)
    add=data["additive"]
    z=np.log(path)
    p=z[ix[:,None]+np.arange(-2,1)].reshape(len(ix),72)
    r=np.round(1e4*np.diff(np.c_[z[ix-3,-1:],p],axis=1),10).reshape(-1,3,24)
    norm=np.linalg.norm(r,axis=2,keepdims=True)
    u=np.divide(r,norm,where=norm>0,out=np.zeros_like(r))
    a=u[:,2]; prev=u[:,[1,0]]
    clean,d=projection(a,prev)
    q,k=projection(a,np.roll(prev,5,axis=2))
    clean_f=summaries(clean); raw=summaries(a)
    fx={"shadow":np.c_[d,clean_f],"turned":np.c_[k,summaries(q)],"raw":np.c_[d,raw]}
    changed=np.sign(np.round(clean_f,12))!=np.sign(np.round(raw,12))
    return {k:data[k] for k in ("daily","compass","additive")}|{
        k:np.c_[add,u] for k,u in fx.items()},changed,fx


def check():
    base_twin.check()
    a=np.eye(24)[:2]
    dummy=np.zeros_like(a)
    dummy[0,2]=dummy[1,2]=1.
    prev=np.stack([a,dummy],axis=1)
    res,d=projection(a,prev)
    assert np.linalg.norm(res)<np.linalg.norm(a)*.1
    rot,_=projection(a,np.roll(prev,5,axis=2))
    np.testing.assert_array_equal(rot,a)
    np.testing.assert_array_equal(projection(a*0.,prev)[0],0.)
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
        out["paired_month"]={k:dict(ci95=np.quantile(boot["shadow"]-boot[k],[.025,.975]).tolist(),
                                    lower_corrected=float(np.quantile(boot["shadow"]-boot[k],.05/3)))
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
    wins={k:sum(f["scores"]["shadow"]["ba"]>f["scores"][k]["ba"] for f in folds.values())
          for k in CONTROLS}
    joined["years_positive"]=wins
    joined["passes"]=bool(min(wins.values())>=4 and all(v["lower_corrected"]>0 for v in joined["paired_month"].values()))
    proof={"t":when,"y":y,"prior":p0,**pp}
    h=sha256()
    for k,v in proof.items():
        h.update(k.encode());h.update(v.tobytes())
    metrics=dict(protocol=PROTOCOL,source_sha256=SOURCE,numpy=np.__version__,available=availability,folds=folds,pooled=joined,whole_sign_changes=changed[0],last6_sign_changes=changed[1],effective_ranks=ranks,twin_content_sha256=up,
                 implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
                 predictions_content_sha256=h.hexdigest())
    out.mkdir(parents=True,exist_ok=True)
    np.savez_compressed(out/"private_predictions.npz",**proof)
    (out/"metrics.json").write_text(json.dumps(metrics,indent=2,sort_keys=True)+"\n")
    print(json.dumps(dict(metrics=joined,whole_sign_changes=changed[0],last6_sign_changes=changed[1],effective_ranks=ranks),sort_keys=True))


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--data",type=Path,default=Path("input"))
    p.add_argument("--out",type=Path,required=True)
    cli=p.parse_args()
    run(cli.data,cli.out)

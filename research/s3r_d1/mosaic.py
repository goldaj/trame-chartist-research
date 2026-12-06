"""MOSAIC: D1 grammar of triangles in the intraday recurrence graph."""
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

PROTOCOL="f141877e6b60e6dff16ed32c4363e1c4236712b0"
CONTROLS=("additive","rewired","degree")


def graph(r):
    move=np.sign(np.round(r.sum(1),10)).astype(int)
    var=np.round(np.abs(r).sum(1),10)
    rank=(var[:,None]>var).sum(1)+((var[:,None]==var).sum(1)-1)/2.
    dt=np.abs(np.arange(8)[:,None]-np.arange(8))
    g=(dt>=2)&(move[:,None]==move)&(move[:,None]!=0)&(np.abs(rank[:,None]-rank)<=2)
    return g,move,rank


def rewire(g):
    edges=list(map(tuple,np.argwhere(np.triu(g,1))))
    for i,(a,b) in enumerate(edges):
        for c,d in edges[i+1:]:
            if len({a,b,c,d})!=4:
                continue
            for k,l in ((c,d),(d,c)):
                if not g[a,k] and not g[b,l]:
                    gg=g.copy()
                    for x,y in ((a,b),(c,d)):
                        gg[x,y]=gg[y,x]=False
                    for x,y in ((a,k),(b,l)):
                        gg[x,y]=gg[y,x]=True
                    return gg
    return g


def features(g,final):
    a=g.astype(int)
    cl=np.diag(a@a@a)
    terminal=cl[-1]/42.
    return np.array([a.sum()/56.,cl.sum()/336.,terminal,final*terminal])


def word(returns):
    g,s,r=graph(returns.reshape(8,3))
    h=rewire(g)
    f,q=features(g,s[-1]),features(h,s[-1])
    plain=np.array([f[0],g[-1].sum()/7.,s[-1],r[-1]/7.])
    return f,q,plain,(not np.array_equal(g,h),not np.array_equal(f,q))


def encode(t,path,ix,vol):
    data=base_twin.encode(t,path,ix,vol)
    add=data["additive"]
    z=np.log(path)
    r=1e4*np.diff(np.c_[z[ix-1,-1:],z[ix]],axis=1)
    f,q,plain,flags=map(np.stack,zip(*(word(x) for x in r)))
    return {k:data[k] for k in ("daily","compass","additive")}|{
        "mosaic":np.c_[add,f],"rewired":np.c_[add,q],"degree":np.c_[add,plain]},flags


def check():
    base_twin.check()
    u=np.zeros((8,8),dtype=bool)
    v=u.copy()
    for a,b in [(0,1),(1,2),(2,0),(3,4),(4,7),(7,3)]:
        u[a,b]=u[b,a]=True
    for a,b in [(0,1),(1,2),(2,3),(3,4),(4,7),(7,0)]:
        v[a,b]=v[b,a]=True
    np.testing.assert_array_equal(u.sum(1),v.sum(1))
    w=rewire(u)
    np.testing.assert_array_equal(u.sum(1),w.sum(1))
    assert not np.array_equal(u,w)
    assert features(u,1)[1]>features(v,1)[1]
    assert features(u,1)[2]>features(v,1)[2]
    t=np.arange(26)*DAY
    p=100*np.exp(np.cumsum(np.sin(np.arange(26*24)*.22)*.01)).reshape(26,24)
    vol=3.+np.cos(np.arange(26*24)*.19).reshape(26,24)
    i=np.array([22])
    a,_=encode(t,p,i,vol)
    z=p*7
    z[23:]*=30.
    g,_=encode(t,z,i,vol*9)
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
        out["paired_month"]={k:dict(ci95=np.quantile(boot["mosaic"]-boot[k],[.025,.975]).tolist(),
                                    lower_corrected=float(np.quantile(boot["mosaic"]-boot[k],.05/3)))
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
    inp,flags=encode(t,paths,ix,volume)
    monitor=when>=int(np.datetime64("2017","s").astype(int))
    changed=flags[monitor].sum(0).tolist()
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
    wins={k:sum(f["scores"]["mosaic"]["ba"]>f["scores"][k]["ba"] for f in folds.values())
          for k in CONTROLS}
    joined["years_positive"]=wins
    joined["passes"]=bool(min(wins.values())>=4 and all(v["lower_corrected"]>0 for v in joined["paired_month"].values()))
    proof={"t":when,"y":y,"prior":p0,**pp}
    h=sha256()
    for k,v in proof.items():
        h.update(k.encode());h.update(v.tobytes())
    metrics=dict(protocol=PROTOCOL,source_sha256=SOURCE,numpy=np.__version__,available=availability,folds=folds,pooled=joined,rewirable=changed[0],token_changed=changed[1],twin_content_sha256=up,
                 implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
                 predictions_content_sha256=h.hexdigest())
    out.mkdir(parents=True,exist_ok=True)
    np.savez_compressed(out/"private_predictions.npz",**proof)
    (out/"metrics.json").write_text(json.dumps(metrics,indent=2,sort_keys=True)+"\n")
    print(json.dumps(dict(metrics=joined,rewirable=changed[0],token_changed=changed[1]),sort_keys=True))


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--data",type=Path,default=Path("input"))
    p.add_argument("--out",type=Path,required=True)
    cli=p.parse_args()
    run(cli.data,cli.out)

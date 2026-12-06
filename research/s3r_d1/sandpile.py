"""SANDPILE: causal grain cascades and signed intraday packet loads."""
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

PROTOCOL="7bcaeeb0540d3975f29aef15c9f752a1c727fec4"
CONTROLS=("additive","turned","uncoupled")


def avalanche(word,coupled):
    piles=[[0]*4,[0]*4]
    lost=[0,0]
    hist=np.zeros((24,2),dtype=int)
    for i,w in enumerate(word):
        if not w:
            continue
        m=0 if w>0 else 1
        state=piles[m]
        state[i%4]+=abs(int(w))
        while any(n>=2 for n in state):
            k=next(j for j,n in enumerate(state) if n>=2)
            state[k]-=2
            hist[i,m]+=1
            if coupled:
                if k>0:state[k-1]+=1
                else:lost[m]+=1
                if k<3:state[k+1]+=1
                else:lost[m]+=1
            else:
                lost[m]+=2
    dep=np.array([np.maximum(word,0).sum(),np.maximum(-word,0).sum()])
    np.testing.assert_array_equal(dep,np.sum(piles,axis=1)+lost)
    assert np.max(piles)<=1
    n=max(1,int(dep.sum()))
    dif=hist[:,0]-hist[:,1]
    return np.array([dif.sum()/n,dif[-6:].sum()/n,min(4.,hist.max()/10.),
                     (sum(piles[0])-sum(piles[1]))/4.])


def encode(t,path,ix,vol):
    data=base_twin.encode(t,path,ix,vol)
    add=data["additive"]
    z=np.log(path)
    r=np.round(1e4*np.diff(np.c_[z[ix-1,-1:],z[ix]],axis=1),10)
    norm=np.maximum(1.,np.median(np.abs(r),axis=1,keepdims=True))
    word=np.sign(r).astype(int)*np.minimum(3,np.floor(np.abs(r)/norm)).astype(int)
    f=np.stack([avalanche(w,True) for w in word])
    q=np.stack([avalanche(w,True) for w in np.roll(word,8,axis=1)])
    n=np.stack([avalanche(w,False) for w in word])
    np.testing.assert_array_equal(f[:,[0,3]],q[:,[0,3]])
    flags=np.c_[np.any(f[:,[1,2]]!=q[:,[1,2]],axis=1),np.any(f!=n,axis=1)]
    return {k:data[k] for k in ("daily","compass","additive")}|{
        k:np.c_[add,u] for k,u in (("sandpile",f),("turned",q),("uncoupled",n))},flags


def check():
    base_twin.check()
    u=np.zeros(24,dtype=int)
    u[20:]=[3,3,3,-3]
    f=avalanche(u,True)
    g=avalanche(np.roll(u,8),True)
    np.testing.assert_array_equal(f[[0,3]],g[[0,3]])
    assert f[1]!=g[1]
    np.testing.assert_array_equal(avalanche(-u,True),f*np.array([-1.,-1.,1.,-1.]))
    np.testing.assert_array_equal(avalanche(np.zeros(24,dtype=int),True),0.)
    assert not np.array_equal(f,avalanche(u,False))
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
        out["paired_month"]={k:dict(ci95=np.quantile(boot["sandpile"]-boot[k],[.025,.975]).tolist(),
                                    lower_corrected=float(np.quantile(boot["sandpile"]-boot[k],.05/3)))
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
    wins={k:sum(f["scores"]["sandpile"]["ba"]>f["scores"][k]["ba"] for f in folds.values())
          for k in CONTROLS}
    joined["years_positive"]=wins
    joined["passes"]=bool(min(wins.values())>=4 and all(v["lower_corrected"]>0 for v in joined["paired_month"].values()))
    proof={"t":when,"y":y,"prior":p0,**pp}
    h=sha256()
    for k,v in proof.items():
        h.update(k.encode());h.update(v.tobytes())
    metrics=dict(protocol=PROTOCOL,source_sha256=SOURCE,numpy=np.__version__,available=availability,folds=folds,pooled=joined,temporal_changes=changed[0],coupled_changes=changed[1],twin_content_sha256=up,
                 implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
                 predictions_content_sha256=h.hexdigest())
    out.mkdir(parents=True,exist_ok=True)
    np.savez_compressed(out/"private_predictions.npz",**proof)
    (out/"metrics.json").write_text(json.dumps(metrics,indent=2,sort_keys=True)+"\n")
    print(json.dumps(dict(metrics=joined,temporal_changes=changed[0],coupled_changes=changed[1]),sort_keys=True))


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--data",type=Path,default=Path("input"))
    p.add_argument("--out",type=Path,required=True)
    cli=p.parse_args()
    run(cli.data,cli.out)

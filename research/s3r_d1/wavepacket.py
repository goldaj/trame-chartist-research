"""WAVEPACKET: nested dyadic representations at 4, 16, and 64 fields."""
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

PROTOCOL="f9ac57071858e992063c216e82237d13451b49cb"


WIDTHS=(4,16,64)


def fields(r):
    total=np.abs(r).sum(1,keepdims=True)
    trend=np.divide(r.sum(1,keepdims=True),total,where=total>0,out=np.zeros_like(total))
    local,global_=[trend],[trend]
    for w in (64,32,16,8,4,2):
        x=r.reshape(-1,64//w,w)
        dx=x[:,:,w//2:].sum(2)-x[:,:,:w//2].sum(2)
        vol=np.abs(x).sum(2)
        local.append(np.divide(dx,vol,where=vol>0,out=np.zeros_like(dx)))
        expected=total*(w/64)
        global_.append(np.clip(np.divide(dx,expected,where=expected>0,out=np.zeros_like(dx)),-4.,4.))
    return np.column_stack(local),np.column_stack(global_)


def encode(t,path,ix,vol):
    data=base_twin.encode(t,path,ix,vol)
    add=data["additive"]
    z=np.log(path)
    p=z[ix[:,None]+np.arange(-2,1)].reshape(len(ix),72)[:,-65:]
    r=np.round(1e4*np.diff(p,axis=1),10)
    f,g=fields(r)
    q,_=fields(np.roll(r,11,axis=1))
    inp={k:data[k] for k in ("daily","compass","additive")}
    extras={}
    for m in WIDTHS:
        for name,x in (("wave",f),("rotation",q),("global",g)):
            key=f"{name}{m}"
            extras[key]=x[:,:m]
            inp[key]=np.c_[add,extras[key]]
    return inp,extras


def check():
    base_twin.check()
    u=np.zeros((2,64))
    u[0,0]=1.
    u[1,6]=1.
    f,_=fields(u)
    np.testing.assert_array_equal(f[0,:4],f[1,:4])
    assert not np.array_equal(f[0,:16],f[1,:16])
    np.testing.assert_array_equal(fields(np.zeros((1,64)))[0],0.)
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


def contrasts():
    return [(f"wave{m}",k) for m in WIDTHS for k in ("additive",f"rotation{m}",f"global{m}")]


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
    out["paired_month"]={}
    for a,b in contrasts():
        diff=boot[a]-boot[b]
        out["paired_month"][f"{a}-{b}"]=dict(delta=score[a]["ba"]-score[b]["ba"],
          ci95=np.quantile(diff,[.025,.975]).tolist(),lower_corrected=float(np.quantile(diff,.05/9)))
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
    inp,extras=encode(t,paths,ix,volume)
    tr=when<int(np.datetime64("2017","s").astype(int))-20*DAY
    ranks={k:int(np.linalg.matrix_rank(z[tr]-z[tr].mean(0))) for k,z in extras.items()}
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
    for a,b in contrasts():
        row=joined["paired_month"][f"{a}-{b}"]
        row["years_won"]=sum(f["scores"][a]["ba"]>f["scores"][b]["ba"] for f in folds.values())
        row["passes"]=bool(row["years_won"]>=4 and row["lower_corrected"]>0)
    joined["passes"]={f"wave{m}":all(v["passes"] for k,v in joined["paired_month"].items() if k.startswith(f"wave{m}-")) for m in WIDTHS}
    proof={"t":when,"y":y,"prior":p0,**pp}
    h=sha256()
    for k,v in proof.items():
        h.update(k.encode());h.update(v.tobytes())
    metrics=dict(protocol=PROTOCOL,source_sha256=SOURCE,numpy=np.__version__,available=availability,folds=folds,pooled=joined,effective_ranks=ranks,twin_content_sha256=up,
                 implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
                 predictions_content_sha256=h.hexdigest())
    out.mkdir(parents=True,exist_ok=True)
    np.savez_compressed(out/"private_predictions.npz",**proof)
    (out/"metrics.json").write_text(json.dumps(metrics,indent=2,sort_keys=True)+"\n")
    print(json.dumps(dict(metrics=joined,effective_ranks=ranks),sort_keys=True))


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--data",type=Path,default=Path("input"))
    p.add_argument("--out",type=Path,required=True)
    cli=p.parse_args()
    run(cli.data,cli.out)

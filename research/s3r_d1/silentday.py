"""SILENTDAY: missing expected BTC volume impulses at the daily horizon."""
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

PROTOCOL="58e1ae1a99647457fea529929afed593d450dcc1"
CONTROLS=("additive","clock_only","marginals")


def activity_inputs(ts,v):
    event=np.zeros(len(v),dtype=bool)
    valid=np.zeros(len(v),dtype=bool)
    ix=np.arange(20,len(v))
    prev=v[ix[:,None]+np.arange(-20,0)]
    valid[ix]=ts[ix]-ts[ix-20]==20*DAY
    event[ix]=(v[ix]>2*np.median(prev,axis=1))&valid[ix]
    age=np.full(len(v),8,dtype=int)
    last=-1
    for i in range(len(ts)):
        if i and ts[i]-ts[i-1]!=DAY:
            last=-1
        if last>=0:
            age[i]=(ts[i]-ts[last])//DAY
        if event[i]:
            last=i
    return event,valid,age


def hazards(ts,event,valid,age):
    wt=(ts//DAY-1+3)%7
    bins=np.searchsorted([1,3,7],age,side="left")
    key=4*wt+bins
    p=np.full(len(ts),.25); q=p.copy()
    ends=ts
    for yr in range(2013,2022):
        a,b=[int(np.datetime64(str(v),"s").astype(int)) for v in (yr,yr+1)]
        train=(ends<a-20*DAY)&valid
        score=(ends>=a)&(ends<b)
        assert train.any()
        prior=event[train].mean()
        h=np.bincount(wt[train],weights=event[train],minlength=7)
        hn=np.bincount(wt[train],minlength=7)
        clock=(h+25*prior)/(hn+25)
        d=np.bincount(key[train],weights=event[train],minlength=28)
        dn=np.bincount(key[train],minlength=28)
        model=(d+30*np.repeat(clock,4))/(dn+30)
        p[score]=model[key[score]]
        q[score]=clock[wt[score]]
    return p,q


def encode(t,path,ix,vol):
    data=base_twin.encode(t,path,ix,vol)
    add=data["additive"]
    e,ok,age=activity_inputs(t,vol.sum(1))
    p,q=hazards(t,e,ok,age)
    act=e[ix]
    valid=ok[ix]
    sign=np.sign(path[ix-1,-1]-path[ix-2,-1])
    p,q=p[ix],q[ix]
    def joint(z):
        a,b=z*~act,(1-z)*act
        return np.c_[a,b,a*sign,b*sign]
    arms=dict(silentday=joint(p),clock_only=joint(q),marginals=np.c_[p,act,p*sign,act*sign])
    extra={k:np.where(valid[:,None],v,0.) for k,v in arms.items()}
    return {k:data[k] for k in ("daily","compass","additive")}|{k:np.c_[add,u] for k,u in extra.items()},(p,q,act,valid),extra


def check():
    base_twin.check()
    t=np.arange(100)*DAY+int(np.datetime64("2012-10-25","s").astype(int))
    v=np.ones(len(t));v[35]=4.
    ev,ok,age=activity_inputs(t,v)
    assert ev[35] and age[35]>7 and age[36]==1
    x,xc=hazards(t,ev,ok,age)
    v[44:]*=30
    q,k,b=activity_inputs(t,v)
    z,zc=hazards(t,q,k,b)
    for a,c in ((x,z),(xc,zc),(ev,q),(age,b)):
        np.testing.assert_array_equal(a[:44],c[:44])
    p=100*np.exp(np.cumsum(np.sin(np.arange(100*24)*.22)*.01)).reshape(100,24)
    vol=3.+np.cos(np.arange(100*24)*.19).reshape(100,24)
    i=np.array([80])
    a,_,_=encode(t,p,i,vol)
    z=p*7
    z[81:]*=30.
    g,_,_=encode(t,z,i,vol*9)
    for k,b in g.items():
        np.testing.assert_allclose(a[k],b,atol=1e-12)


def activity_report(info,use):
    p,q,e,v=info
    pick=use&v
    pp=p[pick]; qq=q[pick]; yy=e[pick]
    bins=np.minimum(4,np.floor(pp*5).astype(int))
    return dict(n=int(pick.sum()),rate=float(yy.mean()),
      brier_hazard=float(np.mean((pp-yy)**2)),brier_clock=float(np.mean((qq-yy)**2)),
      cells=[int((((pp>=.5)==i)&(yy==j)).sum()) for i in (0,1) for j in (0,1)],
      calibration=[dict(n=int((bins==i).sum()),p_sum=float(pp[bins==i].sum()),events=int(yy[bins==i].sum())) for i in range(5)])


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
        out["paired_month"]={k:dict(ci95=np.quantile(boot["silentday"]-boot[k],[.025,.975]).tolist(),
                                    lower_corrected=float(np.quantile(boot["silentday"]-boot[k],.05/3)))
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
    inp,activity,fx=encode(t,paths,ix,volume)
    tr=when<int(np.datetime64("2017","s").astype(int))-20*DAY
    ranks={k:int(np.linalg.matrix_rank(z[tr]-z[tr].mean(0))) for k,z in fx.items()}
    active=activity_report(activity,when>=int(np.datetime64("2017","s").astype(int)))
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
            "last_training_label":int(when[train].max()),"activity":activity_report(activity,score),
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
    wins={k:sum(f["scores"]["silentday"]["ba"]>f["scores"][k]["ba"] for f in folds.values())
          for k in CONTROLS}
    joined["years_positive"]=wins
    joined["passes"]=bool(min(wins.values())>=4 and all(v["lower_corrected"]>0 for v in joined["paired_month"].values()))
    proof={"t":when,"y":y,"prior":p0,**pp}
    h=sha256()
    for k,v in proof.items():
        h.update(k.encode());h.update(v.tobytes())
    metrics=dict(protocol=PROTOCOL,source_sha256=SOURCE,numpy=np.__version__,available=availability,folds=folds,pooled=joined,volume_event=active,effective_ranks=ranks,twin_content_sha256=up,
                 implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
                 predictions_content_sha256=h.hexdigest())
    out.mkdir(parents=True,exist_ok=True)
    np.savez_compressed(out/"private_predictions.npz",**proof)
    (out/"metrics.json").write_text(json.dumps(metrics,indent=2,sort_keys=True)+"\n")
    print(json.dumps(dict(metrics=joined,volume_event=active,effective_ranks=ranks),sort_keys=True))


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--data",type=Path,default=Path("input"))
    p.add_argument("--out",type=Path,required=True)
    cli=p.parse_args()
    run(cli.data,cli.out)

"""TWINTASK: train direction jointly with an auxiliary magnitude label."""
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

from time import perf_counter
import torch
from torch import nn

PROTOCOL="20158318bda4ea40ee13c121c323795c43f93aa8"
CONTROLS=("additive","single","turned")
SEEDS=(7,29,101)


def target(c,ix,train):
    x=np.abs(np.diff(np.log(c[ix[:,None]+np.arange(-20,1)]),axis=1))
    past=np.maximum(.25e-4,np.median(x,axis=1))
    f=np.abs(np.log(c[ix+1]/c[ix]))/past
    threshold=np.median(f[train])
    return f[train]>threshold


def fit(a,b,y,aux,amount,seed,steps=120):
    torch.manual_seed(seed)
    mean=a.mean(0)
    scale=np.maximum(1.,a.std(0))
    train,score=[torch.as_tensor((f-mean)/scale,dtype=torch.float32) for f in (a,b)]
    yt=torch.as_tensor(np.column_stack([y,aux]),dtype=torch.float32)
    net=nn.Sequential(nn.Linear(a.shape[1],16),nn.Tanh(),nn.Linear(16,16),nn.Tanh(),nn.Linear(16,2))
    opt=torch.optim.AdamW(net.parameters(),lr=.003,weight_decay=.001)
    loss=nn.BCEWithLogitsLoss()
    rng=np.random.default_rng(seed)
    for _ in range(steps):
        j=rng.integers(len(a),size=256)
        opt.zero_grad()
        out=net(train[j])
        (loss(out[:,0],yt[j,0])+amount*loss(out[:,1],yt[j,1])).backward()
        opt.step()
    with torch.no_grad():
        return net(score)[:,0].sigmoid().numpy(), sum(p.numel() for p in net.parameters())


def check():
    base_twin.check()
    rng=np.random.default_rng(20261206)
    z=rng.standard_normal((42,14))
    c=10*np.exp(np.cumsum(rng.standard_normal(53)*.01))
    ix=np.arange(20,51)
    tr=ix<45
    a=target(c,ix,tr)
    c[46:]*=41
    np.testing.assert_array_equal(target(c,ix,tr),a)
    y=rng.random(28)>.5
    u=rng.random(28)>.5
    score,n=fit(z[:28],z[28:],y,u,0.,7,steps=3)
    v,n2=fit(z[:28],z[28:],y,~u,0.,7,steps=3)
    assert n==n2==546
    np.testing.assert_array_equal(score,v)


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
        out["paired_month"]={k:dict(ci95=np.quantile(boot["twintask"]-boot[k],[.025,.975]).tolist(),
                                    lower_corrected=float(np.quantile(boot["twintask"]-boot[k],.05/3)))
                             for k in CONTROLS}
    return out


def run(folder,out):
    torch.set_num_threads(1)
    torch.use_deterministic_algorithms(True)
    check()
    assert sha256(files(folder,"H1")[0].read_bytes()).hexdigest()==SOURCE
    ts,p,v=read("H1",folder)
    t,paths=daily(ts,p)
    vt,volume=daily(ts,v)
    np.testing.assert_array_equal(t,vt)
    ix=cohort(t)
    y=paths[ix+1,-1]>paths[ix,-1]
    when=t[ix+1]
    inp=base_twin.encode(t,paths,ix,volume)["additive"]
    availability=int(inp[when>=int(np.datetime64("2017","s").astype(int)),-1].sum())
    all_preds={k:[] for k in ("constant","additive","twintask","single","turned")}
    all_t=[];all_y=[];all_prior=[];folds={}; times={}
    for year in range(2017,2022):
        a,b=[int(np.datetime64(str(v),"s").astype(int)) for v in (year,year+1)]
        train=when<a-20*DAY
        score=(when>=a)&(when<b)
        assert when[train].max()+20*DAY<when[score].min() and when[score].max()<END
        prior=float(y[train].mean())
        pp={"constant":np.full(score.sum(),prior),"additive":ridge(inp[train],inp[score],y[train])}
        aux=target(paths[:,-1],ix,train)
        shuffle=np.random.default_rng(20261206).permutation(aux)
        for k,extra,amount in (("twintask",aux,.25),("single",aux,0.),("turned",shuffle,.25)):
            tic=perf_counter()
            fits=[fit(inp[train],inp[score],y[train],extra,amount,seed) for seed in SEEDS]
            pp[k]=np.mean([p.astype(float) for p,n in fits],axis=0)
            assert all(n==546 for p,n in fits)
            times[k]=times.get(k,0.)+perf_counter()-tic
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
    wins={k:sum(f["scores"]["twintask"]["ba"]>f["scores"][k]["ba"] for f in folds.values())
          for k in CONTROLS}
    joined["years_positive"]=wins
    joined["passes"]=bool(min(wins.values())>=4 and all(v["lower_corrected"]>0 for v in joined["paired_month"].values()))
    proof={"t":when,"y":y,"prior":p0,**pp}
    h=sha256()
    for k,v in proof.items():
        h.update(k.encode());h.update(v.tobytes())
    metrics=dict(protocol=PROTOCOL,source_sha256=SOURCE,numpy=np.__version__,torch=torch.__version__,params=546,available=availability,folds=folds,pooled=joined,
                 implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
                 predictions_content_sha256=h.hexdigest())
    out.mkdir(parents=True,exist_ok=True)
    np.savez_compressed(out/"private_predictions.npz",**proof)
    (out/"metrics.json").write_text(json.dumps(metrics,indent=2,sort_keys=True)+"\n")
    (out/"timing.json").write_text(json.dumps(times,indent=2,sort_keys=True)+"\n")
    print(json.dumps(joined,sort_keys=True))


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--data",type=Path,default=Path("input"))
    p.add_argument("--out",type=Path,required=True)
    cli=p.parse_args()
    run(cli.data,cli.out)

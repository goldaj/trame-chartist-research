"""Fixed-feature capacity × duration pilot for next-day BTC direction."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
from time import perf_counter
import numpy as np
import torch
from torch import nn
from research.s3r_exotic.dr8 import SOURCE,read,files,month,confusion,ba
from research.s3r_exotic.orbit import ridge
from research.s3r_d1.compass_d1 import daily,cohort,DAY,END
from research.s3r_d1 import twin

PROTOCOL="a01c91f0568e21edb70da032981e725e913dd4e0"
WIDTHS=(8,32,128)
STEPS=(10,40,160)
SEEDS=(7,29,101)
CONTRASTS=(("w128s160","w8s160"),("w128s160","w128s10"),("w128s160","ridge"))


def fit(train,score,y,width,seed,steps=STEPS):
    torch.manual_seed(seed)
    mean=train.mean(0)
    scale=np.maximum(1,train.std(0))
    x,z=[torch.as_tensor((f-mean)/scale,dtype=torch.float32) for f in (train,score)]
    yt=torch.as_tensor(y,dtype=torch.float32)
    net=nn.Sequential(nn.Linear(x.shape[1],width),nn.Tanh(),nn.Linear(width,width),nn.Tanh(),nn.Linear(width,1))
    opt=torch.optim.AdamW(net.parameters(),lr=.003,weight_decay=.001)
    loss=nn.BCEWithLogitsLoss()
    out={}
    for step in range(1,max(steps)+1):
        opt.zero_grad()
        loss(net(x).flatten(),yt).backward()
        opt.step()
        if step in steps:
            with torch.no_grad():
                out[step]=net(z).flatten().sigmoid().numpy()
    return out,sum(p.numel() for p in net.parameters())


def check():
    twin.check()
    rng=np.random.default_rng(42)
    x=rng.normal(size=(144,5))
    y=rng.random(144)>.5
    p,n=fit(x[:120],x[120:],y[:120],8,7,(1,2))
    q,_=fit(x[:120],x[120:],y[:120],8,7,(1,2))
    one,_=fit(x[:120],x[120:121],y[:120],8,7,(1,2))
    assert n==129
    for step in p:
        np.testing.assert_array_equal(p[step],q[step])
        np.testing.assert_allclose(p[step][0],one[step][0],atol=1e-7,rtol=0)


def scores(y,p,prior):
    return dict(ba=float(ba(confusion(y,p,prior).sum(0))),brier=float(np.mean((p-y)**2)))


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
    x=twin.encode(t,paths,ix,volume)["additive"]
    yy,tt,threshold=[],[],[]
    preds={}
    folds={}
    params={}
    times={}
    for year in range(2017,2022):
        a,b=[int(np.datetime64(str(v),"s").astype(int)) for v in (year,year+1)]
        train=when<a-20*DAY
        score=(when>=a)&(when<b)
        assert when[train].max()+20*DAY<when[score].min() and when[score].max()<END
        prior=float(y[train].mean())
        pp={"ridge":np.clip(ridge(x[train],x[score],y[train]),0,1)}
        for w in WIDTHS:
            tic=perf_counter()
            parts=[]
            for seed in SEEDS:
                z,n=fit(x[train],x[score],y[train],w,seed)
                parts.append(z)
            times[str(w)]=times.get(str(w),0)+perf_counter()-tic
            params[str(w)]=n
            for step in STEPS:
                pp[f"w{w}s{step}"]=np.mean([z[step].astype(float) for z in parts],axis=0)
        folds[str(year)]={"n":int(score.sum()),"train_n":int(train.sum()),"prior":prior,
            "scores":{k:scores(y[score],p,prior) for k,p in pp.items()}}
        yy.append(y[score]);tt.append(when[score]);threshold.append(np.full(score.sum(),prior))
        for k,p in pp.items():
            preds.setdefault(k,[]).append(p)
    yy,tt,threshold=map(np.concatenate,(yy,tt,threshold))
    assert len(yy)==1826
    pp={k:np.concatenate(p) for k,p in preds.items()}
    blocks,inv=np.unique(month(tt),return_inverse=True)
    draws=np.random.default_rng(20261206).integers(len(blocks),size=(2000,len(blocks)))
    boot={}
    pooled={}
    for k,p in pp.items():
        cm=confusion(yy,p,threshold)
        boot[k]=ba(np.array([cm[inv==i].sum(0) for i in range(len(blocks))])[draws].sum(1))
        pooled[k]=scores(yy,p,threshold)
    paired={}
    for aa,b in CONTRASTS:
        delta=boot[aa]-boot[b]
        lower=float(np.quantile(delta,.05/3))
        wins=sum(f["scores"][aa]["ba"]>f["scores"][b]["ba"] for f in folds.values())
        paired[f"{aa}-{b}"]=dict(delta=pooled[aa]["ba"]-pooled[b]["ba"],ci95=np.quantile(delta,[.025,.975]).tolist(),lower=lower,wins=wins,passes=lower>0 and wins>=4)
    h=sha256()
    for k,v in {"t":tt,"y":yy,"prior":threshold,**pp}.items():
        h.update(k.encode());h.update(v.tobytes())
    metrics=dict(protocol=PROTOCOL,source_sha256=SOURCE,n=len(yy),torch=torch.__version__,numpy=np.__version__,params=params,pooled=pooled,paired=paired,folds=folds,predictions_content_sha256=h.hexdigest(),implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest())
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(metrics,indent=2,sort_keys=True)+"\n")
    (out/"timing.json").write_text(json.dumps(times,indent=2,sort_keys=True)+"\n")
    print(json.dumps({"pooled":pooled,"paired":paired,"cpu_wall_seconds":times},sort_keys=True))


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--data",type=Path,default=Path("input"))
    p.add_argument("--out",type=Path,required=True)
    cli=p.parse_args()
    run(cli.data,cli.out)

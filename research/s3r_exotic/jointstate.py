"""JOINTSTATE: marginal direction from four sign-amplitude categories."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
from time import perf_counter
import numpy as np
import torch
from torch import nn
from research.s3r_exotic.dr8 import H1,SOURCE,read,files,month,confusion,ba
from research.s3r_exotic.orbit import ridge
from research.s3r_exotic import cut
from research.s3r_exotic.dr8 import cohort
from research.s3r_exotic.orbit import fields
from research.s3r_exotic.tide import clock
from research.s3r_exotic.ember import compact

PROTOCOL="88caba0ff7c25f918f547211746a1fc73295dce1"
SEEDS=(7,29,101)
CONTRASTS=(("joint","ridge"),("joint","marginal"),("joint","turned"))


def amplitude(p,j,k,tr):
    past=1e4*np.abs(np.diff(np.log(p[j[tr,None]+np.arange(-20,1)]),axis=1))
    v=np.maximum(.25,np.median(past,axis=1))
    target=1e4*np.abs(np.log(p[k[tr]]/p[j[tr]]))/v
    return target>np.median(target)


def permute(z,y):
    out=z.copy()
    rng=np.random.default_rng(20261206)
    for label in (False,True):
        take=y==label
        out[take]=rng.permutation(z[take])
    return out


def marginal(logits):
    return torch.logsumexp(logits[:,2:],dim=1)-torch.logsumexp(logits[:,:2],dim=1)


def fit(train,score,y,aux,mode,seed,steps=72):
    torch.manual_seed(seed)
    mean=train.mean(0)
    scale=np.maximum(1,train.std(0))
    x,z=[torch.as_tensor((f-mean)/scale,dtype=torch.float32) for f in (train,score)]
    yt=torch.as_tensor(y,dtype=torch.float32)
    joint=torch.as_tensor(2*y.astype(int)+aux.astype(int),dtype=torch.int64)
    net=nn.Sequential(nn.Linear(x.shape[1],16),nn.Tanh(),nn.Linear(16,16),nn.Tanh(),nn.Linear(16,4))
    opt=torch.optim.AdamW(net.parameters(),lr=.003,weight_decay=.001)
    batches=np.random.default_rng(seed)
    for _ in range(steps):
        opt.zero_grad()
        i=batches.integers(len(x),size=1024)
        scores=net(x[i])
        if mode=="marginal":
            loss=nn.functional.binary_cross_entropy_with_logits(marginal(scores),yt[i])
        else:
            loss=nn.functional.cross_entropy(scores,joint[i])
        loss.backward()
        opt.step()
    with torch.no_grad():
        return marginal(net(z)).sigmoid().numpy(),sum(v.numel() for v in net.parameters())


def check():
    cut.check()
    u=torch.tensor([[3.,2.,1.,0.],[2.,-3.,4.,.5]])
    torch.testing.assert_close(marginal(u).sigmoid(),u.softmax(dim=1)[:,2:].sum(1))
    r=np.random.default_rng(42)
    a=r.normal(size=(144,22)); y=r.random(144)>.5
    scale=r.random(144)>.5
    v=permute(scale,y)
    for side in (False,True):
        assert scale[y==side].sum()==v[y==side].sum()
    c1,n=fit(a[:120],a[120:],y[:120],scale[:120],"joint",7,steps=2)
    c2,n2=fit(a[:120],a[120:],y[:120],scale[:120],"joint",7,steps=2)
    assert n==n2==708
    np.testing.assert_array_equal(c1,c2)
    p=np.exp(np.cumsum(r.normal(size=42)*.01)); j=np.arange(20,40); tr=j<36
    u=amplitude(p,j,j+1,tr)
    p[37:]*=41.
    np.testing.assert_array_equal(u,amplitude(p,j,j+1,tr))


def scores(y,p,prior):
    return dict(ba=float(ba(confusion(y,p,prior).sum(0))),brier=float(np.mean((p-y)**2)))


def run(folder,out,manifest):
    torch.set_num_threads(1)
    torch.use_deterministic_algorithms(True)
    check()
    assert sha256(files(folder,"H1")[0].read_bytes()).hexdigest()==SOURCE
    minute_hashes=cut.validate_minute_sources(folder,manifest)
    ts,p,v=read("H1",folder)
    mt,mp,_=read("M1",folder)
    j,k,has=cohort(ts,p,v)
    j,k=j[has],k[has]
    when=ts[j]+2*H1
    y=p[k]>p[j]
    ret=1e4*np.diff(np.log(p[j[:,None]+np.arange(-20,1)]),axis=1)
    hour=np.c_[fields(ret,4),clock(when-H1)[:,:4]]
    pv,ok=cut.pivot_describe(ts[j],p[j],mt,mp)
    f,mask=cut.describe(ts[j],p[j],mt,mp)
    np.testing.assert_array_equal(ok,mask)
    x=np.c_[hour,pv["whole"],compact(f["cushion"])["post"]]
    yy,tt,threshold=[],[],[]
    preds={}
    folds={}
    params={}
    times={}
    for year in range(2017,2022):
        a,b=[int(np.datetime64(str(v),"s").astype(int)) for v in (year,year+1)]
        train=when<a-20*H1
        score=(when>=a)&(when<b)
        assert when[train].max()+20*H1<when[score].min() and when[score].max()<int(np.datetime64("2022","s").astype(int))
        prior=float(y[train].mean())
        pp={"ridge":ridge(x[train],x[score],y[train]),"hour":ridge(hour[train],hour[score],y[train])}
        aux=amplitude(p,j,k,train)
        for name,label in (("joint",aux),("marginal",aux),("turned",permute(aux,y[train]))):
            tic=perf_counter()
            rs=[fit(x[train],x[score],y[train],label,name,seed) for seed in SEEDS]
            pp[name]=np.mean([p.astype(float) for p,n in rs],axis=0)
            params[name]=rs[0][1]
            times[name]=times.get(name,0)+perf_counter()-tic
        folds[str(year)]={"n":int(score.sum()),"train_n":int(train.sum()),"prior":prior,
            "scores":{k:scores(y[score],p,prior) for k,p in pp.items()}}
        yy.append(y[score]);tt.append(when[score]);threshold.append(np.full(score.sum(),prior))
        for name,probs in pp.items():
            preds.setdefault(name,[]).append(probs)
    yy,tt,threshold=map(np.concatenate,(yy,tt,threshold))
    assert len(yy)==43800
    assert np.all(tt[:-1]<tt[1:])
    pp={k:np.concatenate(p) for k,p in preds.items()}
    with np.load(Path("exotic54/private_predictions.npz"),allow_pickle=False) as ref:
        for aa,bb in ((tt,ref["t"]),(yy,ref["y"]),(threshold,ref["prior"]),(pp["ridge"],ref["cut"])):
            np.testing.assert_array_equal(aa,bb)
    blocks,inv=np.unique(month(tt),return_inverse=True)
    draws=np.random.default_rng(20261206).integers(len(blocks),size=(2000,len(blocks)))
    boot={}
    pooled={}
    for name,probs in pp.items():
        cm=confusion(yy,probs,threshold)
        boot[name]=ba(np.array([cm[inv==i].sum(0) for i in range(len(blocks))])[draws].sum(1))
        pooled[name]=scores(yy,probs,threshold)
    paired={}
    for aa,b in CONTRASTS:
        delta=boot[aa]-boot[b]
        lower=float(np.quantile(delta,.05/3))
        wins=sum(f["scores"][aa]["ba"]>f["scores"][b]["ba"] for f in folds.values())
        paired[f"{aa}-{b}"]=dict(delta=pooled[aa]["ba"]-pooled[b]["ba"],ci95=np.quantile(delta,[.025,.975]).tolist(),lower=lower,wins=wins,passes=lower>0 and wins>=4)
    h=sha256()
    proof={"t":tt,"y":yy,"prior":threshold,**pp}
    for k,v in proof.items():
        h.update(k.encode());h.update(v.tobytes())
    metrics=dict(protocol=PROTOCOL,source_sha256=SOURCE,minute_hashes=minute_hashes,n=len(yy),torch=torch.__version__,numpy=np.__version__,params=params,pooled=pooled,paired=paired,folds=folds,predictions_content_sha256=h.hexdigest(),implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest())
    out.mkdir(parents=True,exist_ok=True)
    np.savez_compressed(out/"private_predictions.npz",**proof)
    (out/"metrics.json").write_text(json.dumps(metrics,indent=2,sort_keys=True)+"\n")
    (out/"timing.json").write_text(json.dumps(times,indent=2,sort_keys=True)+"\n")
    print(json.dumps({"pooled":pooled,"paired":paired,"cpu_wall_seconds":times},sort_keys=True))


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--data",type=Path,default=Path("input"))
    p.add_argument("--out",type=Path,required=True)
    p.add_argument("--manifest",type=Path,required=True)
    cli=p.parse_args()
    run(cli.data,cli.out,cli.manifest)

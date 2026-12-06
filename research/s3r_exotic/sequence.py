"""SEQUENCE: gated convolution and matched ordered-window controls."""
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

PROTOCOL="aadcc4a957d4003495dcccf7f85664632d879ceb"
ARMS=("conv","rotation","flat","terminal")
SEEDS=(7,29)
CONTRASTS=tuple(("conv",k) for k in ("rotation","flat","terminal","ridge"))


class Gated(nn.Module):
    def __init__(self,d):
        super().__init__()
        self.conv=nn.Conv1d(d,32,3)
        self.head=nn.Linear(32,1)

    def forward(self,x):
        a,b=self.conv(nn.functional.pad(x.transpose(1,2),(2,0))).chunk(2,dim=1)
        h=torch.tanh(a)*torch.sigmoid(b)
        return self.head(torch.cat((h[:,:,-1],h.mean(2)),dim=-1)).flatten()


def pack(t,x):
    want=t[:,None]-H1*np.arange(7,-1,-1)
    j=np.minimum(np.searchsorted(t,want),len(t)-1)
    avail=t[j]==want
    assert avail[:,-1].all() and (j[avail]<=np.broadcast_to(np.arange(len(t))[:,None],j.shape)[avail]).all()
    return np.where(avail[:,:,None],x[j],0.),avail


def rotate(t,x):
    q=(np.arange(7)[None,:]+1+(cut.splitmix(t)%6).astype(int)[:,None])%7
    return np.concatenate((x[np.arange(len(x))[:,None],q],x[:,-1:]),axis=1)


def subset(t,train,score):
    ts=t[train]
    boundary=ts[len(ts)*3//4]
    fit=train&(t<boundary-28*H1)
    valid=train&(t>=boundary)
    assert t[fit].max()+28*H1<t[valid].min() and t[valid].max()+20*H1<t[score].min()
    return fit,valid


def fit(x,y,train,valid,score,arch,seed):
    torch.manual_seed(seed)
    xx=torch.as_tensor(np.asarray(x,dtype=np.float32))
    ytr=torch.as_tensor(y[train],dtype=torch.float32)
    yv=torch.as_tensor(y[valid],dtype=torch.float32)
    a=xx[train];v=xx[valid];z=xx[score]
    if arch in ("conv","rotation"):
        net=Gated(a.shape[2])
    else:
        width=8 if arch=="flat" else 32
        net=nn.Sequential(nn.Linear(a.shape[1],width),nn.Tanh(),nn.Linear(width,1),nn.Flatten(0))
    optimizer=torch.optim.AdamW(net.parameters(),lr=.003,weight_decay=.001)
    loss=nn.BCEWithLogitsLoss()
    draws=np.random.default_rng(seed)
    train_sample=np.linspace(0,len(a)-1,min(1024,len(a)),dtype=int)
    checkpoints={}
    best=None
    for step in range(1,193):
        j=draws.integers(len(a),size=512)
        optimizer.zero_grad()
        loss(net(a[j]),ytr[j]).backward()
        optimizer.step()
        if step in (16,64,192):
            with torch.no_grad():
                local=float(loss(net(v),yv))
                checkpoints[str(step)]=dict(validation_bce=local,fit_bce=float(loss(net(a[train_sample]),ytr[train_sample])))
                if best is None or local<best[0]:
                    best=(local,step,net(z).sigmoid().numpy())
    return best[2],dict(selected=best[1],checkpoints=checkpoints),sum(p.numel() for p in net.parameters())


def check():
    cut.check()
    t=np.r_[np.arange(5),np.arange(6,520)]*H1
    x=np.arange(len(t))[:,None].astype(float)
    q,avail=pack(t,x)
    assert not avail[5,-2] and avail[5,-1]
    z=x.copy(); z[5:]+=100
    np.testing.assert_array_equal(q[:5],pack(t,z)[0][:5])
    w=rotate(t,q)
    np.testing.assert_array_equal(w[:,-1],q[:,-1])
    np.testing.assert_array_equal(np.sort(w[:,:7],axis=1),np.sort(q[:,:7],axis=1))
    ix=np.arange(len(t))
    tr=ix<325;sc=ix>=350
    ft,val=subset(t,tr,sc)
    y=(ix%2)==0
    z1,info,_=fit(q,y,ft,val,sc,"conv",7)
    y[sc]=~y[sc]
    z2,info2,_=fit(q,y,ft,val,sc,"conv",7)
    np.testing.assert_array_equal(z1,z2)
    assert info==info2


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
    seq,avail=pack(when,x)
    raw=np.concatenate((seq,avail[:,:,None]),axis=2)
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
        ft,va=subset(when,train,score)
        tx=x[ft]
        seq_norm=(seq-tx.mean(0))/np.maximum(1.,tx.std(0))
        v=np.concatenate((np.where(avail[:,:,None],seq_norm,0.),avail[:,:,None]),axis=2)
        arms={"conv":v,"rotation":rotate(when,v),"flat":v.reshape(len(v),-1),"terminal":v[:,-1,:]}
        flat=raw.reshape(len(raw),-1)
        pp={"ridge":ridge(x[train],x[score],y[train]),"ridgeflat":ridge(flat[train],flat[score],y[train])}
        graph={}
        for name,a0 in arms.items():
            tic=perf_counter()
            parts=[]
            graph[name]={}
            for seed in SEEDS:
                z,info,n=fit(a0,y,ft,va,score,name,seed)
                parts.append(z.astype(float))
                graph[name][str(seed)]=info
            times[name]=times.get(name,0)+perf_counter()-tic
            params[name]=n
            pp[name]=np.mean(parts,axis=0)
        folds[str(year)]={"n":int(score.sum()),"train_n":int(train.sum()),"prior":prior,"inner_fit_n":int(ft.sum()),"inner_validation_n":int(va.sum()),"curves":graph,
            "scores":{k:scores(y[score],p,prior) for k,p in pp.items()}}
        yy.append(y[score]);tt.append(when[score]);threshold.append(np.full(score.sum(),prior))
        for k,p in pp.items():
            preds.setdefault(k,[]).append(p)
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
    for k,p in pp.items():
        cm=confusion(yy,p,threshold)
        boot[k]=ba(np.array([cm[inv==i].sum(0) for i in range(len(blocks))])[draws].sum(1))
        pooled[k]=scores(yy,p,threshold)
    paired={}
    for aa,b in CONTRASTS:
        delta=boot[aa]-boot[b]
        lower=float(np.quantile(delta,.05/4))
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

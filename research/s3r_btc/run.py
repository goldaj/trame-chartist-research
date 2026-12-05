"""Rejeu local S3.1A. No network, no trading, only bounded local BTC panels."""
import argparse
from concurrent.futures import ProcessPoolExecutor
from itertools import product
from hashlib import sha256
import json
from pathlib import Path
import math
import time

import numpy as np
from numpy.lib.stride_tricks import sliding_window_view
import torch
from torch import nn

from research.continuous_direction.models import ContinuousDirectionModel
from research.token_grammar.diagnostics import signed_uniform_grammar, fit_signed_quantile_grammar
from .panel import START_MONITOR, END_MONITOR

HORIZONS=("D1","H1","M1")
ARMS=("G0a","G0b","G1","G2","CX1-32","CX1-96")
SEEDS=(20261025,20261026,20261027)
WIDTHS=(3,4,5,6,8,12,16,20)
GLOBAL={}
STEPS=200


def digest(*arrays):
    h=sha256()
    for a in arrays:
        b=np.asarray(a)
        h.update(str(b.shape).encode())
        h.update(b.astype(b.dtype.newbyteorder("<"),copy=False).tobytes(order="C"))
    return h.hexdigest()


def statehash(m):
    return digest(*[p.detach().numpy() for p in m.parameters()])


def descriptors(x):
    """Descriptor family and validity of each slot of each temporal token."""
    groups=[]
    masks=[]
    for w in WIDTHS:
        block=sliding_window_view(x,w,axis=1)
        p=np.concatenate((np.zeros((*block.shape[:2],1)),np.cumsum(block,axis=-1)),axis=-1)
        net=p[...,-1]
        l1=np.abs(block).sum(axis=-1)
        half=w//2
        g=np.stack((net,np.abs(block).mean(axis=-1),block.std(axis=-1),np.ptp(p,axis=-1),
            block[...,-1],p.max(axis=-1),p.min(axis=-1),net-p.max(axis=-1),net-p.min(axis=-1),
            net/(l1+1e-8),(block>0).mean(axis=-1),
            block[...,half:].sum(axis=-1)-block[...,:half].sum(axis=-1)),axis=-1)
        groups.append(np.pad(g,((0,0),(w-1,0),(0,0))))
        masks.append(np.broadcast_to(np.arange(20)[:,None]>=w-1,(20,12)))
    # descriptors major, windows minor; first 4 descriptors x 8 windows = 32.
    return (np.stack(groups,axis=-1).reshape(len(x),20,96),
            np.stack(masks,axis=-1).reshape(20,96))


def normalized_descriptors(tr,te):
    x,m=descriptors(tr)
    z,n=descriptors(te)
    assert np.array_equal(m,n)
    mu=np.array([x[:,m[:,i],i].mean() for i in range(96)])
    sd=np.array([x[:,m[:,i],i].std() for i in range(96)])
    sd=np.maximum(sd,1e-8)
    return (np.where(m[None,:,:],(x-mu)/sd,0.),np.where(m[None,:,:],(z-mu)/sd,0.),mu,sd)


def encode_ordinal(x,grammar):
    i=np.searchsorted(grammar.boundaries_bps,np.abs(x),side="left")
    return np.sign(x)*np.asarray(grammar.centers_bps)[i]


def tensor(x,extra=None,d=0):
    a=np.zeros((len(x),20,97),dtype=np.float64)
    a[:,:,0]=x
    if extra is not None:a[:,:,1:1+d]=extra[:,:,:d]
    return torch.from_numpy(a)


def prepare(h):
    p=np.load(h+".npz",allow_pickle=False)
    tx,mx=(p[k+"_x"] for k in ("train","monitor"))
    ty,my=(p[k+"_y"] for k in ("train","monitor"))
    tt,mt=(p[k+"_label_ts"] for k in ("train","monitor"))
    assert tt.max()<START_MONITOR<=mt.min() and mt.max()<END_MONITOR
    scale=float(tx.std())
    assert scale>0
    q=fit_signed_quantile_grammar(tx.ravel().tolist())
    g=signed_uniform_grammar()
    a,b,mean,sd=normalized_descriptors(tx,mx)
    sets={
        "G0a":tuple(tensor(np.floor(v/10.+.5)*10./scale) for v in (tx,mx)),
        "G0b":tuple(tensor(v/scale) for v in (tx,mx)),
        "G1":tuple(tensor(encode_ordinal(v,g)/scale) for v in (tx,mx)),
        "G2":tuple(tensor(encode_ordinal(v,q)/scale) for v in (tx,mx)),
        "CX1-32":(tensor(tx/scale,a,32),tensor(mx/scale,b,32)),
        "CX1-96":(tensor(tx/scale,a,96),tensor(mx/scale,b,96)),
    }
    origin_vol=np.digitize(mx.std(axis=1),np.quantile(tx.std(axis=1),(1/3,2/3)))
    realized=np.digitize(np.abs(my),np.quantile(np.abs(ty),(1/3,2/3)))
    metadata={key:int(p[key]) for key in ("raw_rows","eligible_train","eligible_monitor","zero_volume_rows","stride","max_parsed_open")}
    metadata.update(n_train=len(ty),n_monitor=len(my),train_end=int(tt.max()),monitor_range=[int(mt.min()),int(mt.max())],
        cohort_sha256=digest(tx,mx,ty,my,tt,mt),scale_bps=scale,train_prior=float(np.mean(ty[ty!=0]>0)),
        g2_edges=list(q.boundaries_bps),g2_centers=list(q.centers_bps),
        cx_norm_sha256=digest(mean,sd),input_sha256=json.loads(str(p["source_sha256"])))
    return (sets,torch.from_numpy(ty/scale),my,p["monitor_anchor"],p["monitor_target"],mt,origin_vol,realized,metadata)


class Expanded(ContinuousDirectionModel):
    def __init__(self,width,depth,mode):
        super().__init__(width=width,depth=depth,context=20,mode=mode)
        old=self.input_proj
        self.input_proj=nn.Linear(97,width,dtype=torch.float64)
        with torch.no_grad():
            self.input_proj.weight[:,0].copy_(old.weight[:,0])
            self.input_proj.bias.copy_(old.bias)
    def forward(self,x):
        hidden=self.input_proj(x)
        for block in self.blocks:
            hidden=block(hidden)
        z=self.last_norm(hidden[:,-1])
        return self.return_head(z).squeeze(-1),self.direction_head(z).squeeze(-1)


def metrics(y,pred,anchor,actual,p_up,prior,mask=None):
    if mask is None:mask=np.ones(len(y),dtype=bool)
    y,pred,anchor,actual=y[mask],pred[mask],anchor[mask],actual[mask]
    z=np.sign(pred);up=y>0;dn=y<0;nf=up|dn
    forecast=anchor*np.exp(pred/10000)
    error=np.abs(forecast-actual)
    ba=(np.mean(z[up]==1)+np.mean(z[dn]==-1))/2 if up.any() and dn.any() else None
    brier=skill=None
    if p_up is not None and nf.any():
        brier=float(np.square(p_up[mask][nf]-up[nf]).mean())
        denominator=float(np.square(prior-up[nf]).mean())
        if denominator:skill=1-brier/denominator
    return {"n":len(y),"n_nonflat":int(nf.sum()),"ba":None if ba is None else float(ba),
            "accuracy":float(np.mean(z==np.sign(y))),"up_rate":float(np.mean(z>0)),
            "mae_bps":float(np.mean(error/anchor)*10000),"mae_usd":float(error.mean()),
            "amp_mae":float(np.mean(np.abs(np.abs(pred)-np.abs(y)))),
            "brier":brier,"brier_skill":skill}


def worker(h,w,d,mode,seed,steps):
    data,yt,y,anchor,actual,ts,vol,move,meta=GLOBAL[h]
    batches=np.random.default_rng(seed).integers(0,len(yt),size=(steps,16))
    runs=[]
    for arm in ARMS:
        start=time.perf_counter()
        train,monitor=data[arm]
        torch.manual_seed(seed)
        m=Expanded(w,d,mode)
        initial=statehash(m)
        opt=torch.optim.AdamW(m.parameters(),lr=.003,weight_decay=.001)
        for ix in batches:
            opt.zero_grad(set_to_none=True)
            loss=m.loss(train[ix],yt[ix])
            if not torch.isfinite(loss):
                raise ArithmeticError("nonfinite loss")
            loss.backward()
            torch.nn.utils.clip_grad_norm_(m.parameters(),5.,error_if_nonfinite=True)
            opt.step()
        m.eval()
        with torch.no_grad():
            estimates=[m(z) for z in monitor.split(96)]
            mu=torch.cat([x[0] for x in estimates]).numpy()*meta["scale_bps"]
            p=torch.cat([x[1] for x in estimates]).sigmoid().numpy()
        pred=mu if mode=="regression" else np.where(p>=.5,1.,-1.)*np.abs(mu)
        if not np.all(np.isfinite(pred)) or np.any(np.abs(pred)>100000):
            raise ArithmeticError("invalid predictions (never clipped)")
        pp=None if mode=="regression" else p
        records=metrics(y,pred,anchor,actual,pp,meta["train_prior"])
        records["volatility_regimes"]=[metrics(y,pred,anchor,actual,pp,meta["train_prior"],vol==j) for j in range(3)]
        records["realized_amplitude"]=[metrics(y,pred,anchor,actual,pp,meta["train_prior"],move==j) for j in range(3)]
        for year in (2020,2021):
            ids=ts.astype("datetime64[s]").astype("datetime64[Y]").astype(int)+1970==year
            records[str(year)]=metrics(y,pred,anchor,actual,pp,meta["train_prior"],ids)
        runs.append((dict(records, horizon=h,arm=arm,width=w,depth=d,mode=mode,seed=seed,
                     initial=initial, final=statehash(m),prediction_sha256=digest(pred,p),
                     parameters=sum(x.numel() for x in m.parameters()),seconds=time.perf_counter()-start),pred,p))
    if len({r[0]["initial"] for r in runs})!=1: raise AssertionError("different initializations")
    return runs


def baseline(h,kind="persistence"):
    data,yt,y,anchor,actual,ts,v,_,meta=GLOBAL[h]
    if kind=="persistence":
        predicted=np.zeros_like(y)
    elif kind=="drift":
        predicted=np.full_like(y,float(yt.mean())*meta["scale_bps"])
    elif kind=="ridge":
        from sklearn.linear_model import Ridge
        tr,te=data["G0b"]
        fit=Ridge(alpha=1.).fit(tr[...,0].numpy(),yt.numpy())
        predicted=fit.predict(te[...,0].numpy())*meta["scale_bps"]
    else:
        raise ValueError(kind)
    return metrics(y,predicted,anchor,actual,np.full(len(y),meta["train_prior"]),meta["train_prior"])


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out",type=Path,required=True)
    parser.add_argument("--jobs",type=int,default=5)
    parser.add_argument("--smoke",action="store_true")
    args=parser.parse_args()
    torch.set_num_threads(1)
    torch.set_num_interop_threads(1)
    for h in HORIZONS:GLOBAL[h]=prepare(h)
    tasks=list(product(HORIZONS,(16,) if args.smoke else (16,32),
        (1,) if args.smoke else (1,2),("joint",) if args.smoke else ("regression","joint"),
        SEEDS[:1] if args.smoke else SEEDS,(4 if args.smoke else STEPS,)))
    args.out.mkdir(exist_ok=True,parents=True)
    results=[]
    predictions={}
    t=time.perf_counter()
    # Fork read-only precomputed tensors, not the pools or any started optimizer.
    import multiprocessing as mp
    with ProcessPoolExecutor(max_workers=args.jobs,mp_context=mp.get_context("fork")) as pool:
        for i,rs in enumerate(pool.map(worker,*zip(*tasks)),1):
            for row,ret,prob in rs:
                key="-".join(str(row[k]) for k in ("horizon","mode","width","depth","seed","arm"))
                predictions[key]=np.stack((ret,prob))
                results.append(row)
            if args.smoke or i%6==0:print(f"{i}/{len(tasks)} groupes ({i*len(ARMS)} fits), {time.perf_counter()-t:.1f}s",flush=True)
    (args.out/"raw_aggregate.json").write_text(json.dumps({
        "synthetic":False,"status":"smoke" if args.smoke else "historical_exploratory",
        "torch":str(torch.__version__),"numpy":np.__version__,"seeds":SEEDS[:1] if args.smoke else SEEDS,
        "steps":tasks[0][-1],"context":20,"workers":args.jobs,"wall":time.perf_counter()-t,
        "meta":{h:GLOBAL[h][-1] for h in HORIZONS},"persistence":{h:baseline(h) for h in HORIZONS},
        "drift":{h:baseline(h,"drift") for h in HORIZONS},"ridge":{h:baseline(h,"ridge") for h in HORIZONS},
        "fits":results},ensure_ascii=False,allow_nan=False,indent=2)+"\n")
    np.savez_compressed(args.out/"private_predictions.npz",**predictions)
    print("Fits terminés :",len(results),flush=True)


if __name__=="__main__":
    main()

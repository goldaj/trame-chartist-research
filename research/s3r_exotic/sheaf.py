"""SHEAF: relative multiscale fields at matched decoder capacity on the causal H1 cohort."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.s3r_exotic.dr8 import H1, SOURCE, read, files, START_MONITOR, cohort, month, confusion, ba
from research.s3r_exotic.orbit import fields as orbit_fields, ridge

PROTOCOL = "8bebb4d6ca20d3be95183be7a50bbd0d84c01102"


import torch
from torch import nn
from research.s3r_exotic.braid import braid

SEEDS=(20261206,20261207)


def normalize(a,b):
    mu,sd=a.mean(axis=0),a.std(axis=0)
    active=np.ptp(a,axis=0)>0
    tf=lambda x: np.where(active,np.clip((x-mu)/np.maximum(sd,1e-8),-6,6),0).astype(np.float32)
    return tf(a),tf(b)


def pad(x):
    return np.pad(x,((0,0),(0,121-x.shape[1])))


def pack(a,b):
    return (pad(a),pad(b))


def state(model):
    return np.concatenate([p.detach().numpy().ravel() for p in model.parameters()])


def fit(a,b,y,width,seed,ix):
    torch.manual_seed(seed)
    m=nn.Sequential(nn.Linear(121,width),nn.SiLU(),nn.Linear(width,width),nn.SiLU(),nn.Linear(width,1))
    initial=sha256(state(m).tobytes()).hexdigest()
    yy=torch.tensor(y,dtype=torch.float32)
    x=torch.from_numpy(a)
    optimizer=torch.optim.AdamW(m.parameters(),lr=.003,weight_decay=.001)
    for indices in ix:
        optimizer.zero_grad(set_to_none=True)
        loss=nn.functional.binary_cross_entropy_with_logits(m(x[indices]).squeeze(-1),yy[indices])
        loss.backward()
        optimizer.step()
    weights=state(m)
    with torch.inference_mode():
        pred=np.concatenate([m(s).sigmoid().numpy()[:,0] for s in torch.from_numpy(b).split(1024)])
    assert np.isfinite(pred).all()
    return pred,weights,initial


from research.s3r_exotic.tide import clock


def localized(ts,close,j):
    ri=np.arange(len(ts))
    consecutive=ri-np.maximum.accumulate(np.where(np.r_[False,np.diff(ts)==H1],0,ri))
    ret=np.r_[0.,1e4*np.diff(np.log(close))]
    groups=[]
    masks=[]
    for w in (4,8,16,32,64,128):
        m=consecutive[j]>=w
        z=ret[j[m,None]+np.arange(1-w,1)]
        p=np.c_[np.zeros(len(z)),np.cumsum(z,axis=1)]
        R=np.maximum(.25,np.median(np.abs(z),axis=1))
        vr=np.ptp(p,axis=1)
        end=p[:,-1]
        lower,upper=p.min(axis=1),p.max(axis=1)
        stats=np.column_stack((end/np.maximum(.25,np.abs(z).sum(1)),np.abs(z).mean(1)/R,z.std(1)/R,
            vr/(R*np.sqrt(w)),np.sign(end[:,None]-p[:,:-1]).mean(1)/2,(end-lower)/np.maximum(R,vr)-.5,
            (z>0).mean(1)-.5,(z[:,w//2:].mean(1)-z[:,:w//2].mean(1))/R,(upper-end)/R,(end-lower)/R,z[:,-1]/R))
        x=np.zeros((len(j),12))
        x[m]=np.c_[stats,np.ones(len(stats))]
        groups.append(x)
        masks.append(m)
    relation=[np.where((masks[k]&masks[k+1])[:,None],groups[k][:,:8]-groups[k+1][:,:8],0) for k in range(5)]
    return np.column_stack(groups),np.column_stack(relation)


def check():
    x=np.arange(20.).reshape(5,4)
    a,b=normalize(np.c_[x,np.ones(5)],np.c_[x,100*np.ones(5)])
    np.testing.assert_array_equal(a,b)
    assert a.shape==(5,5) and not a[:,-1].any() and pad(a).shape==(5,121)
    t=np.arange(140)*H1
    close=np.arange(140.)+1
    j=np.array([138])
    a,b=localized(t,close,j)
    assert a.shape==(1,72) and b.shape==(1,40)
    close[-1]=1
    np.testing.assert_array_equal(localized(t,close,j)[0],a)
    t[136:]+=H1
    assert not any(z.any() for z in localized(t,close,j))


def run(folder,out):
    check()
    torch.set_num_threads(1)
    torch.use_deterministic_algorithms(True)
    assert sha256(files(folder,"H1")[0].read_bytes()).hexdigest()==SOURCE
    ts, close, vol=read("H1",folder)
    j,k,have=cohort(ts,close,vol)
    lim=ts[j]+2*H1
    data=[]
    for mask in (lim<START_MONITOR,lim>=START_MONITOR):
        sel=mask&have
        i=j[sel]
        x=1e4*np.diff(np.log(close[i[:,None]+np.arange(-20,1)]),axis=1)
        data.append((x,close[k[sel]]>close[i],lim[sel],vol[k[sel]]>0,i))
    (x,y,tx,_,ix),(z,yz,tz,available,iz)=data
    assert (len(y),len(yz))==(60779,17520)
    rate=float(y.mean())
    xorb,zorb=np.c_[orbit_fields(x,4),clock(tx-H1)[:,:4]],np.c_[orbit_fields(z,4),clock(tz-H1)[:,:4]]
    oa,ob=normalize(xorb,zorb)
    wa,ra=localized(ts,close,ix)
    wb,rb=localized(ts,close,iz)
    inputs={
        "raw":pack(*normalize(np.c_[xorb,x],np.c_[zorb,z])),
        "anchor_dup":pack(np.tile(oa,(1,15))/np.float32(np.sqrt(15)),
                         np.tile(ob,(1,15))/np.float32(np.sqrt(15))),
        "sheaf":pack(*normalize(np.c_[xorb,wa,ra],np.c_[zorb,wb,rb])),
        "no_relations":pack(*normalize(np.c_[xorb,wa],np.c_[zorb,wb])),
    }
    assert all(a.shape[1]==b.shape[1]==121 for a,b in inputs.values())
    pred={"constant":np.full(len(z),rate),"ridge_anchor":ridge(xorb,zorb,y)}
    weights={}
    runlog={}
    for width in (16,384):
        for seed in SEEDS:
            ii=np.random.default_rng(seed).integers(len(y),size=(400,64))
            initial=set()
            lot=sha256(ii.tobytes()).hexdigest()
            for name,(a,b) in inputs.items():
                key=f"{name}_{width}_{seed}"
                p,weights[key],init=fit(a,b,y,width,seed,ii)
                assert len(weights[key])=={16:2241,384:195073}[width]
                initial.add(init)
                pred[key]=p
                runlog[key]=dict(initial=init,final=sha256(weights[key].tobytes()).hexdigest(),batch=lot,
                                 parameters=len(weights[key]))
            assert len(initial)==1
        for name in inputs:
            pred[f"{name}_{width}"]=np.mean([pred[f"{name}_{width}_{seed}"] for seed in SEEDS],axis=0)
    um,g=np.unique(month(tz),return_inverse=True)
    draws=np.random.default_rng(20261206).integers(len(um),size=(2000,len(um)))
    agg,boot={},{}
    for k,p in pred.items():
        c=confusion(yz,p,rate)
        block=np.array([c[g==i].sum(axis=0) for i in range(len(um))])
        boot[k]=ba(block[draws].sum(axis=1))
        agg[k]=dict(ba=float(ba(c.sum(axis=0))),brier=float(np.mean((p-yz)**2)),
                    ci95=np.quantile(boot[k],[.025,.975]).tolist(),ba_target_volume_positive=float(ba(c[available].sum(axis=0))))
    diffs={a+"_vs_"+b:np.quantile(boot[a]-boot[b],[.025,.975]).tolist()
           for a,b in (("sheaf_384","ridge_anchor"),("sheaf_384","anchor_dup_384"),("sheaf_384","no_relations_384"))}
    p={"label_ts":tz,"y":yz,**pred}
    h=sha256()
    for k,v in p.items():
        h.update(k.encode())
        h.update(v.tobytes())
    out.mkdir(parents=True,exist_ok=True)
    np.savez_compressed(out/"private_predictions.npz",**p)
    np.savez_compressed(out/"private_weights.npz",**weights)
    r=dict(protocol=PROTOCOL,source_sha256=SOURCE,train_n=len(y),monitor_n=len(yz),months=len(um),scores=agg,
           deltas_ci95=diffs,runlog=runlog,torch=str(torch.__version__),train_prior=rate,numpy=np.__version__,code_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
           predictions_content_sha256=h.hexdigest(),column_counts={k:dict(n=u.shape[1],constant=int((np.ptp(u,axis=0)==0).sum()),
            unique=len({sha256(col.tobytes()).hexdigest() for col in u.T})) for k,(u,_) in inputs.items()})
    (out/"metrics.json").write_text(json.dumps(r,indent=2,sort_keys=True)+"\n")
    for k,s in agg.items():
        print(f"{k:16} {s['ba']*100:.3f}% {s['brier']:.6f}")
    print(diffs)


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--data",type=Path,default=Path("input"))
    p.add_argument("--out",type=Path,required=True)
    args=p.parse_args()
    run(args.data,args.out)

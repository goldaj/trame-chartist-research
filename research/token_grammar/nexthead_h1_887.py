"""H1-887: causal next-symbol auxiliary label as a training-only task."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.eraquota_h1_885 import frames
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit
PROTOCOL="3ece44c633c1481d4d3c9269403dc68c9a5860c2"
SEEDS=(20261209,20261210)
WIDTH=(8,32)
ESTEPS=(20,80)
LR=.08
L2=.001

def sig(x):
    return 1/(1+np.exp(-np.clip(x,-40,40)))

def soft(x):
    z=np.exp(x-x.max(axis=1,keepdims=True))
    return z/z.sum(axis=1,keepdims=True)

def learn(x,y,z,ev,width,seed,alpha):
    rng=np.random.default_rng(seed)
    n,d=x.shape
    w=rng.normal(size=(d,width))/np.sqrt(d); b=np.zeros(width)
    h=rng.normal(size=width)/np.sqrt(width); c=np.log(y.mean()/(1-y.mean()))
    a=rng.normal(size=(width,3))/np.sqrt(width); k=np.zeros(3)
    targets=np.eye(3)[z]
    out={}
    for i in range(1,ESTEPS[-1]+1):
        layer=np.tanh(x@w+b)
        dir_=sig(layer@h+c)
        aux=soft(layer@a+k)
        e=(dir_-y)/n; j=alpha*(aux-targets)/n
        err=(e[:,None]*h+j@a.T)*(1-layer**2)
        w-=LR*(x.T@err+L2*w); b-=LR*err.sum(0)
        h-=LR*(layer.T@e+L2*h); c-=LR*e.sum()
        a-=LR*(layer.T@j+L2*a); k-=LR*j.sum(0)
        if i in ESTEPS:
            f=np.tanh(ev@w+b)
            out[i]=sig(f@h+c),soft(f@a+k)
    return out


def sym_score(z,p):
    p=np.asarray(p);guess=p.argmax(1)
    return dict(n=len(z),counts=np.bincount(z,minlength=3).tolist(),
        macro_recall=float(np.mean([np.mean(guess[z==k]==k) for k in range(3)])),
        accuracy=float((guess==z).mean()),logloss=float(-np.log(np.clip(p[np.arange(len(z)),z],1e-12,1)).mean()))


def check():
    rng=np.random.default_rng(42);x=rng.normal(size=(120,5)); y=x[:,0]>0
    z=rng.integers(3,size=len(x))
    a=learn(x,y,z,x,8,2,0.)[20][0]
    b=learn(x,y,2-z,x,8,2,0.)[20][0]
    np.testing.assert_array_equal(a,b)
    assert np.max(abs(a-learn(x,y,z,x,8,2,.5)[20][0]))>1e-4


def run(out):
    check();root=Path(".");f=root/"input"
    pins=tr.validate_minute_sources(f,root/"input-manifest.json")
    assert sha256(tr.files(f,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,base=tr.hourly(root,54);t,y,p,q=(dt[n] for n in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    ht,hx=read("H1",f,tr.H1);mt,mx=read("M1",f,60)
    stamp=lambda z:int(np.datetime64(z,"s").astype(int))
    ts=ht[ht>=stamp("2013-01-01")]
    old,oo=gather(ht,np.log(hx[:,3]),ts,tr.H1,1); yy=old[:,-1]>old[:,0]
    ii=np.searchsorted(ts,t)
    assert np.array_equal(ts[ii],t) and np.array_equal(yy[ii],y)
    disk,ok,_=frames(mt,mx,ts-3*tr.H1)
    next_idx=np.minimum(np.arange(len(ts))+1,len(ts)-1)
    avail=oo&ok&ok[next_idx]&(ts[next_idx]==ts+tr.H1)
    codes=lambda x:np.where(x[:,0]>0,np.where(x[:,2]<0,1,2),0)
    z0=codes(disk["affine"]);z=z0[next_idx]
    f=np.c_[disk["affine"],disk["robust"]]
    train=avail&(ts<stamp("2017-01-01")-20*tr.H1)
    adj=avail[ii];take=ii[adj]
    assert train.sum()>34000 and adj.sum()>43000 and z[train].min()==0 and z[train].max()==2
    assert (ts[next_idx[train]]-2*tr.H1).max()<(t[adj]-3*tr.H1).min()
    mu=f[train].mean(0);sd=np.maximum(f[train].std(0),.05)
    x=np.clip((f-mu)/sd,-5,5)
    X,Y,Z=x[train],yy[train],z[train]
    ev=x[take];freq=np.bincount(Z,minlength=3)/len(Z)
    trans=np.ones((3,3))
    np.add.at(trans,(z0[train],Z),1)
    trans/=trans.sum(1,keepdims=True)
    symbols=dict(marginal=sym_score(z[take],np.tile(freq,(len(take),1))),
        transition=sym_score(z[take],trans[z0[take]]))
    pv={"base":q.copy(),"ridge":q.copy()}
    pv["ridge"][adj]=np.clip(q[adj]+.5*fit(f,yy,train,take),0,1)
    seed_archive={};detail={}
    for width in WIDTH:
        for mode,txt,a in (("dir",Z,0.),("true",Z,.5),("shift",np.roll(Z,168),.5)):
            replay=[learn(X,Y,txt,ev,width,seed,a) for seed in SEEDS]
            for i in ESTEPS:
                label=f"{mode}{width}_{i}"
                label="cross" if label=="true32_80" else label
                pair=[(np.clip(q[adj]+.5*(rr[i][0]-Y.mean()),0,1),rr[i][1]) for rr in replay]
                val=np.mean([v[0] for v in pair],0)
                stem=np.mean([v[1] for v in pair],0)
                pv[label]=q.copy();pv[label][adj]=val
                detail[label]=[]
                for j,seed in enumerate(SEEDS):
                    pred=q.copy()
                    pred[adj]=pair[j][0]
                    s=tr.confusion(y,pred,p).sum(0)
                    detail[label].append(dict(seed=seed,ba=float(tr.ba(s)),brier=float(np.mean((pred-y)**2))))
                if a:
                    symbols[label]=sym_score(z[take],stem)
                    seed_archive["sym_"+label]=stem
    obj=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),reference_sha256=base,
      minute_pins=pins,h1_sha256=tr.SOURCE,seed=list(SEEDS),widths=WIDTH,steps=ESTEPS,lr=LR,l2=L2,
      n_train=int(train.sum()),n_eval=int(adj.sum()),train_symbol_counts=np.bincount(Z,minlength=3).tolist(),
      symbol_metrics=symbols,directional_seeds=detail,pooled=summary(t,y,p,pv),
      matched=summary(t[adj],y[adj],p[adj],{k:v[adj] for k,v in pv.items()}))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(obj,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,support=adj,z_next=z[take],**pv,**seed_archive)

if __name__=="__main__":
    run(Path(sys.argv[1]))

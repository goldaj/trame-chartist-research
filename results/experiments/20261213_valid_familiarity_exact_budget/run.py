"""D1-812: a TRAIN-only radius gate on two frozen minute grammar representations."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr, brackettruce_d1_807 as af, jointtighten_d1_808 as bh
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit
PROTOCOL="e7a4c1cbf593a8753f85e88ca3107197b091b9df"
SEED=20261209

def radii(a,b,k=10,leave=False):
    d=np.maximum(0,(a*a).sum(1)[:,None]+(b*b).sum(1)[None,:]-2*a@b.T)
    if leave:
        assert np.array_equal(a,b)
        np.fill_diagonal(d,np.inf)
    return np.sqrt(np.partition(d,k-1,axis=1)[:,k-1])


def check():
    a=np.arange(4,dtype=float)[:,None]
    np.testing.assert_array_equal(radii(a,a,1,True),np.ones(4))
    np.testing.assert_array_equal(radii(a,a,1),np.zeros(4))
    assert radii(np.array([[12.]]),a,1).item()==9.


def masks(x,train,ev,ts):
    gg=(x[:,0]>0).astype(int)*2+(x[:,6]>0)
    out={k:np.zeros(len(ev),bool) for k in ("q50","q80","q95","groups","random80")}
    detail={}
    for i in range(4):
        sel=train&(gg==i);obs=(gg[ev]==i)
        n=int(sel.sum());e=int(obs.sum())
        row=dict(n_train=n,n_eval=e);detail[str(i)]=row
        if n<40:continue
        mu=x[sel].mean(0);sd=np.maximum(.05,x[sel].std(0))
        u=(x[sel]-mu)/sd
        radius=np.quantile(radii(u,u,10,True),[.5,.8,.95])
        v=(x[ev[obs]]-mu)/sd
        vv=radii(v,u)
        for k,r in zip(("q50","q80","q95"),radius):
            out[k][obs]=vv<=r+1e-12
        out["groups"][obs]=True
        fake=lambda t:int.from_bytes(sha256(f"{SEED}:{int(t)}".encode()).digest()[:8],"big")/(2**64)
        out["random80"][obs]=[fake(t)<.8 for t in ts[ev[obs]]]
        row.update(radius=radius.tolist(),eval_quantiles=np.quantile(vv,[0,.5,1.]).tolist() if len(vv) else [])
    return out,detail


def run(out):
    check();af.check();bh.check()
    root=Path(".");f=root/"input"
    pins=tr.validate_minute_sources(f,root/"input-manifest.json")
    assert sha256(tr.files(f,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,base=tr.daily_record(root,38);t,y,p,q=(dt[n] for n in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    ht,hx=read("H1",f,tr.H1);mt,mx=read("M1",f,60)
    stamp=lambda x:int(np.datetime64(x,"s").astype(int))
    ts=ht[(ht>=stamp("2013-01-01"))&(ht%tr.DAY==0)]
    old,oo=gather(ht,np.log(hx[:,3]),ts,tr.DAY,1);yy=old[:,-1]>old[:,0]
    ii=np.searchsorted(ts,t)
    assert np.array_equal(ts[ii],t) and np.array_equal(yy[ii],y)
    end=ts-2*tr.DAY
    a,u=af.forms(mt,mx,end);b,v=bh.forms(mt,mx,end)
    x=np.c_[a["full"],b["full"]]
    assert x.shape[1]==13
    good=oo&u&v
    embargo=stamp("2017-01-01")-20*tr.DAY
    long=(ts<embargo)&good
    short=(ts>=stamp("2015-01-01"))&long
    test=ii[good[ii]];adj=good[ii]
    assert ts[long].max()<end[test].min() and len(test)>1500
    z={"base":q.copy(),"ridge":q.copy()}
    z["ridge"][adj]=np.clip(q[adj]+.5*fit(x,yy,long,test),0,1)
    accept,diag=masks(x,long,test,ts)
    idx=np.flatnonzero(adj)
    for k,m in accept.items():
        a0=idx[m]
        z["cross" if k=="q80" else k]=q.copy()
        z["cross" if k=="q80" else k][a0]=z["ridge"][a0]
    orig=q>p; ridge=z['ridge']>p; true=z['cross']>p
    flip=true!=orig; allow=ridge!=orig
    assert np.all(~flip|allow) and flip.sum()==199 and int(accept['q80'].sum())==1255
    def score(a):
        return float((a[y].mean()+(~a[~y]).mean())/2)
    assert round(score(true)*100,3)==52.841
    yr=t.astype('datetime64[s]').astype('datetime64[Y]').astype(int)
    gg=(x[ii,0]>0).astype(int)*2+(x[ii,6]>0)
    strata=[]
    for year in np.unique(yr):
        for group in range(4):
            for side in (0,1):
                cell=(yr==year)&(gg==group)&(orig==side)
                pool=np.flatnonzero(cell&allow);n=int((cell&flip).sum())
                if n:strata.append((pool,n))
    assert sum(n for _,n in strata)==flip.sum()
    def sim():
        preds=[]
        for i in range(32):
            rng=np.random.default_rng(2026121300+i); f=np.zeros(len(y),bool)
            for pool,n in strata:
                f[rng.choice(pool,n,replace=False)]=1
            assert np.all(~f|allow) and f.sum()==flip.sum()
            preds.append(f)
        return preds
    seq=sim()
    assert all(np.array_equal(a,b) for a,b in zip(seq,sim()))
    sc=[score(orig^m) for m in seq];ba=score(true)
    print(json.dumps(dict(n=len(y),baseline=score(orig),ridge=score(ridge),true=ba,flips=int(flip.sum()),strata=len(strata),null_min=min(sc),null_median=float(np.median(sc)),null_max=max(sc),above=int(sum(v>ba for v in sc)),equal=int(sum(v==ba for v in sc)),scores=sc),sort_keys=True))
if __name__=="__main__":
    run(None)

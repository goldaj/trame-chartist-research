import json
from hashlib import sha256
from pathlib import Path
import numpy as np
from scipy.special import expit,logit
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler
from source_input import read,H,END,verdict
from duration_input import packets,stream,estimate,unit,SEED,SPLIT
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import bars
from research.trame_parallel.valid_midnight_marker import check_midnight
DAY=86400

def segment(grid,P,hazard):
    seen=[set(),set(),set()];body=np.zeros(3,int);n=0;out=[]
    for t,p in zip(grid,P):
        if None in p:
            seen=[set(),set(),set()];body[:]=0;n=0;continue
        n+=1
        for k,v in enumerate(p):
            seen[k].add(v);body[k]+=v[0]
        ready=verdict(seen,'platform') if hazard is None else unit(SEED,t//H)<hazard[n]
        if ready or n==8:
            b,e,g=np.sign(body)
            out.append((t,n,b*e,b*g))
            seen=[set(),set(),set()];body[:]=0;n=0
    return np.asarray(out,dtype=np.int64)

def gather(grid,P,ends,hazard):
    seg=segment(grid,P,hazard)
    prefix=segment(grid[:len(grid)//2],P[:len(grid)//2],hazard)
    np.testing.assert_array_equal(seg[seg[:,0]<grid[len(grid)//2]],prefix)
    assert seg[:,0].tolist()==[t for t,_,k in stream(grid,P,hazard) if k!='censor']
    out={};lookup=dict(zip(grid,P))
    for t in ends:
        raw=[lookup.get(t-k*H,(None,)*3) for k in range(24)]
        if any(None in a for a in raw):continue
        signals=np.asarray(raw)[:,:,0]
        x=seg[(seg[:,0]>t-DAY)&(seg[:,0]<=t)]
        out[t]=([np.mean(signals[:,0]*signals[:,1]),np.mean(signals[:,0]*signals[:,2]),np.mean(abs(signals[:,0]))],
                [len(x),*x[:,1:].mean(0)] if len(x) else [0]*4)
    return out

def bootstrap(t,y,p,qs):
    _,g=np.unique((t-DAY).astype('datetime64[s]').astype('datetime64[M]'),return_inverse=True)
    stats=[]
    for q in qs:
        hit=(q>p)==y
        stats.append(np.stack([np.bincount(g,weights=~y&hit),np.bincount(g,weights=y&hit)],1))
    den=np.stack([np.bincount(g,weights=~y),np.bincount(g,weights=y)],1)
    ix=np.random.default_rng(SEED).integers(len(den),size=(2000,len(den)))
    count=den[ix].sum(1)
    ok=(count>0).all(1)
    b=(np.asarray(stats)[:,ix[ok],:].sum(2)/count[ok][None,:,:]).mean(-1)
    return len(den),[np.quantile(b[k]-b[j],[.025,.975]).tolist() for k,j in [(1,0),(2,0),(3,0),(4,0),(3,4)]]

if __name__=='__main__':
    check_midnight(1577836800)
    grid,P,_=packets()
    delay=[(None,)*3]+P[:-1]
    cut=(SPLIT-grid[0])//H
    h,risk,close=estimate(stream(grid[:cut],delay[:cut]))
    assert risk.tolist()==[0,1368,1366,802,404,199,114,53,22]
    t,x=read('H1',Path('input'),H)
    j=np.searchsorted(t,END)
    t,a=bars(t[:j],x[:j],DAY,H)
    closes=dict(zip(t,a[:,3]))
    adaptive={};witness={}
    for sl in (slice(0,cut),slice(cut,None)):
        i=grid[sl];p=delay[sl]
        ends=[t for t in i if t%DAY==0]
        adaptive.update(gather(i,p,ends,None))
        witness.update(gather(i,p,ends,h))
    assert adaptive.keys()==witness.keys()
    def features(o,which):
        a,b=adaptive[o];m=np.log(closes[o]/closes[o-DAY])
        return ([m] if which=='momentum' else [m,*a] if which=='table'
                else [m,*(b if which=='platform' else witness[o][1])])
    train=np.array(sorted(o for o in adaptive if o+DAY<SPLIT and all(t in closes for t in (o-DAY,o,o+DAY))))
    ytr=np.array([closes[o+DAY]>closes[o] for o in train])
    data,ref=tr.daily_record(Path('.'),38)
    assert ref=='d3a7e4f0c5a511cc44ee367ad127800241e4e583b856468f699481f81c94ec2b'
    end,y,prior,q=(data[k] for k in ('t','y','prior','additive'))
    keep=(end-DAY>=SPLIT)&(end<END)&np.array([t-DAY in adaptive and t-2*DAY in closes for t in end])
    end,y,prior,q=(a[keep] for a in (end,y,prior,q))
    assert y.dtype==bool and np.all(end%DAY==0)
    np.testing.assert_array_equal([closes[t]>closes[t-DAY] for t in end],y)
    result={};preds=[q]
    for name in ('momentum','table','platform','witness'):
        F=np.array([features(t,name) for t in train]);G=np.array([features(t-DAY,name) for t in end])
        scl=StandardScaler().fit(F)
        lr=LogisticRegression(C=.1,max_iter=300,tol=1e-10).fit(scl.transform(F),ytr)
        bump=np.clip(lr.decision_function(scl.transform(G))-lr.intercept_[0],-1,1)*.25
        preds.append(expit(logit(q)+bump))
        result[name]={}
        if name=='platform':
            frozen=dict(coef=lr.coef_[0].tolist(),intercept=float(lr.intercept_[0]),
                mean=scl.mean_.tolist(),scale=scl.scale_.tolist(),clip=1.0,weight=.25,
                fit_C=.1,fit_tolerance=1e-10,train_end=SPLIT,seed=SEED,
                hazard=h.tolist(),reference_sha=ref)
            serialized=(json.dumps(frozen,sort_keys=True,separators=(',',':'))+'\n').encode()
            Path(__file__).with_name('frozen_model.private.json').write_bytes(serialized)
            result[name]['frozen_model_sha256']=sha256(serialized).hexdigest()
    good=(q>prior)==y
    w=np.where(y,.5/y.sum(),.5/(~y).sum())
    for name,p in zip(['TWIN','momentum','table','platform','witness'],preds):
        ok=(p>prior)==y
        result.setdefault(name,{}).update(BA=float(w@ok),Brier=float(np.mean((p-y)**2)),
               fixes=int((ok&~good).sum()),harms=int((good&~ok).sum()))
    nmon,bands=bootstrap(end,y,prior,preds)
    result.update(n=len(y),ntrain=len(ytr),monitor_months=nmon,bands=bands)
    print(json.dumps(result,sort_keys=True))

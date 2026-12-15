from pathlib import Path
from hashlib import sha1,sha256
import sys,json
import numpy as np
def stamp(y):
    return int(np.datetime64(str(y),'s').astype('int64'))
def sig(x):return 1/(1+np.exp(-np.clip(x,-30,30)))
def fit(z,y,train,test):
    A=z[train]; u=A.mean(0);v=np.maximum(A.std(0),1e-8)
    X=np.c_[np.ones(len(z)),np.clip((z-u)/v,-4,4)]
    X0=X[train];Y=y[train]
    weights=np.where(Y,.5/Y.mean(),.5/(~Y).mean())
    w=np.zeros(X0.shape[1])
    for _ in range(100):
        grad=X0.T@((sig(X0@w)-Y)*weights)/len(Y)
        w-=.25*(grad+.01*np.r_[0,w[1:]])
    return sig(X[test]@w)
PINS=["4c215e549bc5898ef52f299332baf65753384ffa19bd0163ec3b8a3eb3927c5e","5d545a64fe6358f7fad25c60086f91753318c8cff5c213f6dee929efc8eec822","0398e6c1e3989710b5354a32f1da76c6db47cc965e6c0d34a40578f799665e8c","cf00dea50649de3d314e5884b86a36a9744ad8272f0825db0aa7f13389b5c532","3e0a3d9f13ac913e0de20cc0d67e2104c434bb202e045a2638a59395928a2e70"]
def panel():
    import pandas as pd
    result=[]
    for year,pin in zip(range(2017,2022),PINS):
        f=Path(f'input/BTCUSD_bitstamp_1min_{year}.csv.gz')
        assert sha256(f.read_bytes()).hexdigest()==pin
        p=pd.read_csv(f,usecols=['datetime_utc','open','close','volume'])
        t=pd.to_datetime(p.pop('datetime_utc'),utc=True).values.astype('datetime64[s]').astype('int64')
        start=stamp(year);stop=stamp(year+1)
        assert np.all((t>=start)&(t<stop)&(t%60==0)) and np.all(np.diff(t)>0)
        data=np.full(((stop-start)//60,3),np.nan);data[(t-start)//60]=p[['open','close','volume']].to_numpy()
        d=data.reshape(-1,60,3); z=np.isfinite(d).all((1,2))&(d[:,:,:2]>0).all((1,2))&(d[:,:,2]>=0).all(1)&(d[:,:,2].sum(1)>0)
        d[~z]=1
        x=np.log(d[:,:,1]/d[:,:,0]);v=d[:,:,2]; absx=np.abs(x)
        trunk=np.c_[x.sum(1),absx.sum(1),absx.max(1),np.log1p(v.sum(1))]
        result.append((np.arange(start,stop,3600),z,trunk,edge(x,v),edge(np.roll(x,30,axis=1),np.roll(v,30,axis=1))))
    return [np.concatenate(a,axis=0) for a in zip(*result)]
def edge(x,v):
    a=x[:,:10];b=x[:,-10:]
    denom=np.maximum(abs(x).sum(1),1e-12)
    return np.c_[(abs(a).sum(1)+abs(b).sum(1))/denom, a.sum(1)*b.sum(1)/denom**2,
                 (b.sum(1)-a.sum(1))/denom,(v[:,:10].sum(1)+v[:,-10:].sum(1))/v.sum(1)]
def fixture():
    x=np.zeros((1,60));x[0,[0,59]]=[1,-1];s=np.roll(x,30,axis=1)
    assert np.abs(x).sum()==np.abs(s).sum()
    assert edge(x,np.ones_like(x))[0,0]==1 and edge(s,np.ones_like(s))[0,0]==0
def run(ns,c,a,start,pan):
    t,h,y,q,p,test,ok,train,F,amp,valid=ns['load_all']('H1',c,a)
    tt,z,G,X,Y=pan
    want=t-3*h
    j,seen=ns['exact'](tt,want)
    assert np.all(tt[j[seen]]+h==t[seen]-2*h)
    keep=seen&z[j]
    train&=(t>=stamp(start-1))&(t<stamp(start)-h)&valid&keep
    test&=valid
    yy=y[test]; res={}; hit={}
    pb=t[test].astype('datetime64[s]').astype('datetime64[M]')
    B=np.asarray([pb==m for m in np.unique(pb)],dtype=int)
    J=np.random.default_rng(20261215).integers(len(B),size=(2000,len(B)))
    base=q[test]>p[test]
    def score(names, probs, votes):
        hits=(votes==yy)
        hit[names]=hits
        res[names]=dict(BA=float(50*(hits[yy].mean()+hits[~yy].mean())),Brier=float(np.mean((probs-yy)**2)),changed=int(np.sum(votes!=base)))
    score('CUT',q[test],base)
    for name,z in [('trunk',np.c_[q-p,G[j]]),('rotated',np.c_[q-p,G[j],Y[j]]),('boundary',np.c_[q-p,G[j],X[j]])]:
        z=np.where(np.isfinite(z),z,0)
        pr=fit(z,y,train,test)
        score(name,np.where(keep[test],pr,q[test]),np.where(keep[test],pr>.5,base))
    for k in ('CUT','trunk','rotated'):
        d=hit['boundary'].astype(int)-hit[k]
        dd=50*((B@(d*yy))[J].sum(1)/(B@yy)[J].sum(1)+(B@(d*~yy))[J].sum(1)/(B@~yy)[J].sum(1))
        res['boundary_vs_'+k]=dict(BA_points=res['boundary']['BA']-res[k]['BA'],CI=np.quantile(dd,[.025,.975]).tolist())
    return dict(n=int(sum(test)),covered=int(sum(test&keep)),train=int(sum(train)),result=res)
def main():
    fixture();pan=panel()
    f=Path(sys.argv[1]).read_bytes()
    assert sha1(f'blob {len(f)}\0'.encode()+f).hexdigest()=='10c6180e85ec6d893f128f902da9568d4825835b'
    ns={'__name__':'__library__'};exec(f,ns)
    c,a=ns['read']('H1',Path('input'),3600);assert np.all(c<=stamp(2022))
    k=c<stamp(2022);c,a=c[k],a[k]
    assert sha256(c.astype('<i8').tobytes()+a.astype('<f8').tobytes()).hexdigest()==ns['PIN']
    out={}
    for s in (2018,2020):
        b={'__name__':'__library__'};exec(f,b)
        b.update(START=stamp(s),END=stamp(s+2))
        k=c<b['END']
        out[str(s)]=run(b,c[k],a[k],s,pan)
    print(json.dumps(out,indent=2))
if __name__=='__main__':main()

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
        d=data.reshape(-1,60,3); z=np.isfinite(d).all((1,2))&(d[:,:,:2]>0).all((1,2))&(d[:,:,2]>=0).all(1)
        d[~z]=1
        x=np.log(d[:,:,1]/d[:,:,0]);v=d[:,:,2]; absx=np.abs(x)
        result.append((np.arange(start,stop,3600),z,np.c_[x.sum(1),absx.sum(1),imb(x),v.sum(1)]))
    return [np.concatenate(a,axis=0) for a in zip(*result)]
def imb(x):
    y=x*x
    return (np.sign(x)*y).sum(1)/np.maximum(y.sum(1),1e-12)
def context(U,V,Z):
    d=np.sign(U)*Z<0
    k=V*Z
    return np.c_[d.mean(1),k.mean(1),d[:,-8:].mean(1),k[:,-8:].mean(1)]
def fixture():
    x=np.array([[3.,-1,-1],[2,2,-3]])
    assert x.sum(1)[0]==x.sum(1)[1] and np.prod(imb(x))<0
def run(ns,c,a,start,pan):
    t,h,y,q,p,test,ok,train,F,amp,valid=ns['load_all']('D1',c,a)
    tt,z,G=pan
    want=t[:,None]-h-3600*np.arange(25,1,-1)
    j,seen=ns['exact'](tt,want)
    assert np.all(tt[j[seen]]==want[seen]) and np.all(want[:,-1]+3600==t-h-3600)
    keep=(seen&z[j]).all(1)&ok
    U,M,Z,V=G[j].transpose(2,0,1)
    norm=U/np.maximum(M,1e-12)
    G=np.c_[U.sum(1),abs(U).sum(1),abs(U).max(1),np.log1p(V.sum(1))]
    ZZ=np.roll(Z,12,axis=1)
    np.testing.assert_array_equal(np.sort(ZZ,axis=1),np.sort(Z,axis=1))
    X=context(U,norm,Z);Y=context(U,norm,ZZ)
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
    score('TWIN',q[test],base)
    for name,z in [('trunk',G),('rotated',np.c_[G,Y]),('aligned',np.c_[G,X])]:
        z=np.where(np.isfinite(z),z,0)
        pr=fit(z,y,train,test)
        score(name,np.where(keep[test],pr,q[test]),np.where(keep[test],pr>.5,base))
    for k in ('TWIN','trunk','rotated'):
        d=hit['aligned'].astype(int)-hit[k]
        dd=50*((B@(d*yy))[J].sum(1)/(B@yy)[J].sum(1)+(B@(d*~yy))[J].sum(1)/(B@~yy)[J].sum(1))
        res['aligned_vs_'+k]=dict(BA_points=res['aligned']['BA']-res[k]['BA'],CI=np.quantile(dd,[.025,.975]).tolist())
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

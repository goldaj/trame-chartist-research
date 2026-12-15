import sys,hashlib
from pathlib import Path
src=Path(sys.argv[3]).read_bytes().rstrip(b'\n')+b'\n'
assert hashlib.sha256(src).hexdigest()=='257035df6b8eea748875acc080a40f73d6c3616ef68474e0bb58955f7f02cb5c'
a=src.decode()
exec(compile(a.split('\ndef read(',1)[0],sys.argv[3],'exec'))
import pandas as pd
PINS={2019:'0398e6c1e3989710b5354a32f1da76c6db47cc965e6c0d34a40578f799665e8c',
2020:'cf00dea50649de3d314e5884b86a36a9744ad8272f0825db0aa7f13389b5c532',
2021:'3e0a3d9f13ac913e0de20cc0d67e2104c434bb202e045a2638a59395928a2e70'}
def read():
    out={}
    for y,h in PINS.items():
        f=root/f'BTCUSD_bitstamp_1min_{y}.csv.gz';assert hashlib.sha256(f.read_bytes()).hexdigest()==h
        x=pd.read_csv(f,usecols=['datetime_utc','open','close'])
        t=pd.to_datetime(x.datetime_utc,utc=True).to_numpy(dtype='datetime64[s]').astype('int64')
        assert np.all(t%60==0) and np.all(np.diff(t)>0) and max(t)<END
        O=x.open.to_numpy();C=x.close.to_numpy()
        cuts=np.r_[0,np.flatnonzero(np.diff(t//300))+1,len(t)]
        for l,r in zip(cuts,cuts[1:]):
            if r-l==5 and t[l]%300==0 and t[r-1]-t[l]==240:out[int(t[l])+300]=float(np.log(C[r-1]/O[l]))
    return out,PINS
def parse(x,lifo):
    pending=[];side=0;emit=[]
    for t,b in enumerate(x,1):
        if not b:continue
        if not pending or side==b:
            pending.append(t);side=b
        else:
            i=pending.pop(-1 if lifo else 0);emit.append((t,t-i,b))
    return emit,pending
def stats(e,rot=False):
    if not e:return [0,0,0,0]
    t=np.array([v[1] for v in e]);z=np.array([v[2] for v in e])
    if rot:t=np.roll(t,1)
    return [t.sum(),t.max(),t[-1],t@z]
w=[-1,-1,1,1,0,1,-1,1,0]
assert stats(parse(w,True)[0])!=stats(parse(w,False)[0])
for i in range(len(w)):
    for q in (True,False):
        assert parse(w[:i],q)[0]==[e for e in parse(w,q)[0] if e[0]<=i]
assert parse([-1,1,1],True)[1]==[3]

def token(t,b):
    keys=list(range(t-H-35*300,t-H+1,300))
    assert len(keys)==36 and keys[-1]==t-H
    if not all(j in b for j in keys):return None
    r=np.asarray([b[j] for j in keys])
    x=np.where(r>=.0002,1,np.where(r<=-.0002,-1,0))
    L,p=parse(x,True);K,k=parse(x,False)
    assert [(a,c) for a,b0,c in L]==[(a,c) for a,b0,c in K] and len(p)==len(k)
    P=stats(L);Q=stats(K)
    return np.r_[r.sum(),r[-12:].sum(),np.abs(r).sum(),np.sign(r).sum(),P,Q,stats(L,True),int(P!=Q)]

z={k*300:((-1)**k)*.01 for k in range(1,37)};t0=36*300+H
np.testing.assert_equal(token(t0,z),token(t0,{**z,t0:-100}))
assert token(t0,{k:v for k,v in z.items() if k!=36*300}) is None
a=a[a.index('\nb,pins=read()'):]
a=a.replace('np.zeros(10)','np.zeros(17)').replace("('size',[4,5]),('volume',[6,7]),('lag24',[8,9])","('lifo',range(4,8)),('fifo',range(8,12)),('matched',range(12,16))").replace("qualified=int(sum(m&ok)),scores=R","qualified=int(sum(m&ok)),different_summary=int(sum(m&(X[:,16]>0))),scores=R")
assert "('lifo'," in a and "different_summary" in a
exec(compile(a,sys.argv[3],'exec'))


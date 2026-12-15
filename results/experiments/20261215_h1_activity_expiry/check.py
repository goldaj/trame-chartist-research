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
def parse(x,h,A):
    pending=[];side=0;emit=[];expired=0;clock=0
    for t,b in enumerate(x,1):
        clock+=bool(b)
        while pending and (t-pending[0][0]>h or clock-pending[0][1]>A):pending.pop(0);expired+=1
        if not b:continue
        if not pending or side==b:
            pending.append((t,clock));side=b
        else:
            i,j=pending.pop(0);emit.append((t,t-i,b,clock-j))
    assert np.count_nonzero(x)==2*len(emit)+len(pending)+expired
    return emit,pending
def stats(e,k,active=False):
    if not e:return [0,0,0,len(k)]
    t=np.array([v[3 if active else 1] for v in e]);z=np.array([v[2] for v in e])
    return [len(e),t@z,t[-1],len(k)]
w=[1,0,0,0,0,0,-1]
assert parse(w,99,3)[0]==[(7,6,-1,1)] and not parse(w,5,3)[0]
for i in range(len(w)):
    for h,k in [(3,99),(99,3),(5,3)]:
        assert parse(w[:i],h,k)[0]==[e for e in parse(w,h,k)[0] if e[0]<=i]

def token(t,b):
    keys=list(range(t-H-35*300,t-H+1,300))
    assert len(keys)==36 and keys[-1]==t-H
    if not all(j in b for j in keys):return None
    r=np.asarray([b[j] for j in keys])
    x=np.where(r>=.0002,1,np.where(r<=-.0002,-1,0))
    L,p=parse(x,99,3);K,k=parse(x,3,99);G,g=parse(x,5,3)
    P=stats(L,p);Q=stats(K,k)
    return np.r_[r.sum(),r[-12:].sum(),np.abs(r).sum(),np.sign(r).sum(),P,Q,stats(G,g),stats(L,p,True),len(L),sum(e[1]>3 for e in L),int(G!=L)]

z={k*300:((-1)**k)*.01 for k in range(1,37)};t0=36*300+H
np.testing.assert_equal(token(t0,z),token(t0,{**z,t0:-100}))
assert token(t0,{k:v for k,v in z.items() if k!=36*300}) is None
a=a[a.index('\nb,pins=read()'):]
a=a.replace('np.zeros(10)','np.zeros(23)').replace("('size',[4,5]),('volume',[6,7]),('lag24',[8,9])","('activity',range(4,8)),('calendar',range(8,12)),('hybrid',range(12,16)),('activity_units',range(16,20))").replace("qualified=int(sum(m&ok)),scores=R","qualified=int(sum(m&ok)),activity_events=int(X[m,20].sum()),over15=int(X[m,21].sum()),hybrid_changed=int(X[m,22].sum()),scores=R")
assert "('activity'," in a and "hybrid_changed" in a
exec(compile(a,sys.argv[3],'exec'))


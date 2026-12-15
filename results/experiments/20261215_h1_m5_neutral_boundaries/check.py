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
def parse(r,mode):
    L=[];n=0;last=None;held=0
    for v in r:
        n+=1
        strong=(1 if v>0 else -1) if abs(v)>=.0004 else 0
        if strong:held=strong
        c=(1 if v>0 else -1) if mode=='raw' else (held if mode=='hold' else strong)
        if n==8 or (n>=2 and c!=last):
            L.append(n);n=0
        last=c
    return L
a0=np.array([.003,.0001,.003,-.003,.003]*7)
b0=a0.copy();b0[1]*=-1
assert parse(a0,'raw')!=parse(b0,'raw')
for mode in ('raw','hold','neutral'):
    for i in range(len(a0)):
        assert np.cumsum(parse(a0[:i],mode)).tolist()==[int(k) for k in np.cumsum(parse(a0,mode)) if k<=i]
    if mode!='raw':assert parse(a0,mode)==parse(b0,mode)

def summary(x,L):
    end=sum(L);j=end-L[-1]
    return np.array([len(L),sum(x[j:end]),x[j],len(x)-end])
def token(t,b):
    keys=list(range(t-H-35*300,t-H+1,300))
    assert len(keys)==36 and keys[-1]==t-H
    if not all(j in b for j in keys):return None
    r=np.asarray([b[j] for j in keys])
    x=np.where(r>0,1,-1); plans=[parse(r,m) for m in ("raw","hold","neutral")]
    v=np.roll(x.reshape(6,6),2,axis=1).ravel()
    return np.r_[r.sum(),r[-12:].sum(),np.abs(r).sum(),x.sum(),*[q for L in plans for q in (summary(x,L),summary(v,L))],*[len(L) for L in plans]]

z={k*300:((-1)**k)*.01 for k in range(1,37)};t0=36*300+H
np.testing.assert_equal(token(t0,z),token(t0,{**z,t0:-100}))
assert token(t0,{k:v for k,v in z.items() if k!=36*300}) is None
a=a[a.index('\nb,pins=read()'):]
a=a.replace('np.zeros(10)','np.zeros(31)').replace("('size',[4,5]),('volume',[6,7]),('lag24',[8,9])","('raw',range(4,8)),('raw_rotated',range(8,12)),('hold',range(12,16)),('hold_rotated',range(16,20)),('neutral',range(20,24)),('neutral_rotated',range(24,28))").replace("qualified=int(sum(m&ok)),scores=R","qualified=int(sum(m&ok)),avg_cuts=list(X[m&ok,28:31].mean(0)),scores=R")
assert "('hold'," in a and "avg_cuts" in a
exec(compile(a,sys.argv[3],'exec'))


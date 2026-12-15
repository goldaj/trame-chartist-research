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
def parse(x,h):
    v=0;last=0;s=0
    for i,k in enumerate(x,1):
        v+=k
        if abs(v)==h:
            s=v//h;last=i;v=0
    return last,s
def interaction(a,b):
    i,d=a;j,e=b
    if not i or not j:return [0,0,0,0]
    age=j-i
    return [d*e,age,d*e*age,e if abs(age)>=2 else 0]
assert interaction(parse([1,1,1,1],2),parse([1,1,1,1],3))[0]==1
assert interaction(parse([1,1,0,0,-1,-1,-1],2),parse([1,1,0,0,-1,-1,-1],3))[0]==0
assert interaction((1,1),(3,-1))==[-1,2,-2,-1]

def token(t,b):
    keys=list(range(t-H-35*300,t-H+1,300))
    assert len(keys)==36 and keys[-1]==t-H
    if not all(j in b for j in keys):return None
    r=np.asarray([b[j] for j in keys])
    x=np.where(r>=.0002,1,np.where(r<=-.0002,-1,0))
    u=parse(x,2);v=parse(x,3);q=interaction(u,v)
    return np.r_[r.sum(),r[-12:].sum(),np.abs(r).sum(),np.sign(r).sum(),q,[u[1],v[1]],interaction(u,parse(np.roll(x,6),3)),int(q[0]<0 and abs(q[1])<=1),int(q[0]<0 and abs(q[1])>1)]

z={k*300:((-1)**k)*.01 for k in range(1,37)};t0=36*300+H
np.testing.assert_equal(token(t0,z),token(t0,{**z,t0:-100}))
assert token(t0,{k:v for k,v in z.items() if k!=36*300}) is None
a=a[a.index('\nb,pins=read()'):]
a=a.replace('np.zeros(10)','np.zeros(16)').replace("('size',[4,5]),('volume',[6,7]),('lag24',[8,9])","('renewal',range(4,8)),('symbols',range(8,10)),('rotated',range(10,14))").replace("qualified=int(sum(m&ok)),scores=R","qualified=int(sum(m&ok)),opposite_near=int(sum(m&(X[:,14]>0))),opposite_far=int(sum(m&(X[:,15]>0))),scores=R")
assert "('renewal'," in a and "opposite_far" in a
exec(compile(a,sys.argv[3],'exec'))

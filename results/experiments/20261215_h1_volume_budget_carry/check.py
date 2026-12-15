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
        x=pd.read_csv(f,usecols=['datetime_utc','open','close','volume'])
        t=pd.to_datetime(x.datetime_utc,utc=True).to_numpy(dtype='datetime64[s]').astype('int64')
        assert np.all(t%60==0) and np.all(np.diff(t)>0) and max(t)<END
        O=x.open.to_numpy();C=x.close.to_numpy();V=x.volume.to_numpy()
        cuts=np.r_[0,np.flatnonzero(np.diff(t//300))+1,len(t)]
        for l,r in zip(cuts,cuts[1:]):
            if r-l==5 and t[l]%300==0 and t[r-1]-t[l]==240:out[int(t[l])+300]=(float(np.log(C[r-1]/O[l])),float(V[l:r].sum()))
    return out,PINS
def parse(w,h,carry):
    e=[];s=0.
    for i,k in enumerate(w,1):
        s+=k
        if s>=h:
            if carry:
                q,z=divmod(s,h);s=z
            else:
                q=1;s=0.
            e.append((i,int(q)))
    return e,s
def vec(x,e):
    if not e:return [0,0,len(x),0]
    v=e[-1][0];u=e[-2][0] if len(e)>1 else 0
    return [len(e),sum(x[u:v]),len(x)-v,sum(n for _,n in e)]
assert parse([7,1],4,True)==([(1,1),(2,1)],0)
assert parse([7,1],4,False)==([(1,1)],1)
assert parse([1,1],4,True)==([],2)
def token(t,b):
    keys=list(range(t-H-71*300,t-H+1,300))
    assert len(keys)==72 and keys[-1]==t-H
    if not all(j in b for j in keys):return None
    r=np.asarray([b[j] for j in keys]);x=r[36:,0];v=r[36:,1];q=r[:36,1].sum()/6
    if not q>0 or not np.isfinite(r).all() or np.any(r[:,1]<0):return None
    a,s=parse(v,q,True);u,_=parse(v,q,False)
    assert np.isclose(sum(n for _,n in a)*q+s,np.sum(v),rtol=1e-10)
    r0=np.roll(x.reshape(6,6),3,axis=1).ravel()
    return np.r_[x.sum(),x[-12:].sum(),np.abs(x).sum(),np.sign(x).sum(),vec(x,a),vec(x,u),vec(r0,a),int(a!=u)]
z={k*300:(((-1)**k)*.01,float(1+k%13)) for k in range(1,73)};t0=72*300+H
np.testing.assert_equal(token(t0,z),token(t0,{**z,t0:(-100.,1.)}))
assert token(t0,{k:v for k,v in z.items() if k!=5*300}) is None

a=a[a.index('\nb,pins=read()'):]
a=a.replace('np.zeros(10)','np.zeros(17)').replace("('size',[4,5]),('volume',[6,7]),('lag24',[8,9])","('carry',range(4,8)),('reset',range(8,12)),('matched',range(12,16))").replace("qualified=int(sum(m&ok)),scores=R","qualified=int(sum(m&ok)),different_cut=int(sum(m&(X[:,16]>0))),scores=R")
assert "('carry'," in a and "different_cut" in a
exec(compile(a,sys.argv[3],'exec'))


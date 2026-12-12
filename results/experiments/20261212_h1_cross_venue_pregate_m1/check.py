from pathlib import Path
from hashlib import sha256
import numpy as np
from m1_input import get,stamp,H
from order_helper import ba
from research.token_grammar.wickchoir import read
from research.s3r_exotic.binancemark import minutes,load_month,time_month,next_month,MONTHS
def bstrap(y,d,t):
    g=t//86400; m=t.astype('datetime64[s]').astype('datetime64[M]')
    out=np.zeros((2000,4))
    rng=np.random.default_rng(20261212)
    for k in np.unique(m):
        days=np.unique(g[m==k])
        z=np.array([[sum((g==j)&y),sum((g==j)&~y),sum(d[(g==j)&y]),sum(d[(g==j)&~y])] for j in days])
        out+=z[rng.integers(len(z),size=(len(out),len(z)))].sum(1)
    return np.quantile(50*(out[:,2]/out[:,0]+out[:,3]/out[:,1]),[.025,.975])
def side(z):
    p=np.log(z)
    return np.c_[p[:,-1]-p[:,-6],p[:,-1]-p[:,0]]
def run():
    t,y,q,p,a=get();col=[]
    for mo in MONTHS:
        _,mp=minutes(Path('binance_minute_5'),mo,False)
        lo,hi=time_month(mo),time_month(next_month(mo))
        take=np.flatnonzero((t>=lo+2*H)&(t<hi));target=t[take]
        cut=target-H-2*60
        assert np.all(cut+2*60==target-H)
        z0=cut[:,None]-np.arange(15,-1,-1)*60
        zz=[]
        for z in (z0,z0-86400):
            ix=(z-stamp(2017))//60-1
            u=a[np.maximum(ix,0),3];v=np.array([[mp.get(int(w),np.nan) for w in row] for row in z])
            ok=(ix>=0).all(1)&np.isfinite(u).all(1)&np.isfinite(v).all(1)
            u[~ok]=1;v[~ok]=1
            zz.append((u,v,ok))
        u,v,ok=zz[0];pu,pv,old=zz[1]
        assert np.count_nonzero(ok&old)>0
        for j in np.flatnonzero(ok&old)[:3]:
            i=(target[j]-H-stamp(2017))//60-1
            save=a[i,3];a[i,3]*=30
            now=a[(z0[j]-stamp(2017))//60-1,3]
            a[i,3]=save
            np.testing.assert_array_equal(now,u[j])
        col.append((take,ok&old,side(u),side(v),side(pu)-side(pv)))
    take,ok,b,n,l=[np.concatenate(x,axis=0) for x in zip(*col)]
    cut=t[take]>=stamp(2020);tr=~cut&ok;te=cut&ok
    y0,q0,p0=y[take],q[take],p[take]
    e=te # exact paired inferential support
    r0=(q0[e]>=p0[e])==y0[e]
    print('full train, covered train, full monitor, covered monitor',sum(~cut),sum(tr),sum(cut),sum(te))
    print('CUT',ba(y0[e],r0),ba(y0[cut],(q0[cut]>=p0[cut])==y0[cut]))
    for k,V in [('diverge',b-n),('bitstamp',b),('binance',n),('lag',l)]:
        u=V[tr].mean(0);sd=np.maximum(V[tr].std(0),1e-8)
        A=(V[tr]-u)/sd
        beta=np.linalg.solve(A.T@A/len(A)+.1*np.eye(2),A.T@(y0[tr]-q0[tr])/len(A))
        out=q0.copy()
        out[te]=np.clip(q0[te]+.25*((V[te]-u)/sd)@beta,0,1)
        hit=(out[e]>=p0[e])==y0[e];delta=hit.astype(int)-r0
        print(k,ba(y0[e],hit),ba(y0[cut],(out[cut]>=p0[cut])==y0[cut]),float(np.mean((out[e]-y0[e])**2)),
              sum(delta==1),sum(delta==-1),bstrap(y0[e],delta,t[take][e]).tolist(),ba(y0[e],hit|r0))
if __name__=='__main__':run()

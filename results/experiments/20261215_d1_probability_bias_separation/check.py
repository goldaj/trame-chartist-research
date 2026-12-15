import sys,json,hashlib
from pathlib import Path
import numpy as np
from scipy.special import expit,logit
D=86400
def calib(t,y,Z,lag):
    O=t-D;out=np.zeros(len(O));counts=np.zeros(len(O),int)
    for i,k in enumerate(O):
        e=np.searchsorted(t,k,side='left')-lag
        if e<63:continue
        assert t[e-1]<k
        zz=Z[e-63:e];Y=y[e-63:e]
        a=0.
        for _ in range(10):
            p=expit(zz+a)
            a-=(np.sum(p-Y)+16*a)/(np.sum(p*(1-p))+16)
        assert abs(np.sum(expit(zz+a)-Y)+16*a)<1e-8
        out[i]=a;counts[i]=63
    return out,counts
x=np.arange(82)*D;y0=x%3==0;z0=np.zeros(len(x));i=73
a,_=calib(x,y0,z0,0)
b,_=calib(x,np.where(x>=x[i]-D,~y0,y0),z0,0)
np.testing.assert_equal(a[:i+1],b[:i+1])
f=Path(sys.argv[1])
assert hashlib.sha256(f.read_bytes()).hexdigest()=='2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383'
j=np.load(f);t=j['t'];y=j['y'].astype(bool);p=j['prior'];base=j['additive'];o=t-D
assert len(o)==1826 and max(t)<1640995200 and np.all(o%D==0) and np.all(np.diff(o)>0)
assert np.all((base>0)&(base<1)&(p>0)&(p<1))
z=logit(base);h=logit(p); ref=base>p
s,ns=calib(t,y,z,0);d,nd=calib(t,y,z,21)
v=expit(z+s);w=expit(z+d)
preserve=np.where(abs(z-h)<1e-14,ref,(z+s)>(h+s))
np.testing.assert_equal(preserve,ref)
P={'TWIN':(base,ref),'fixed_threshold':(v,v>p),'shift_both':(v,preserve),'lag21':(w,w>p)}
out={}
for yr in (2020,2021):
    m=o.astype('datetime64[s]').astype('datetime64[Y]').astype(int)+1970==yr
    Y=y[m];B=ref[m];hit0=B==Y
    _,g=np.unique(o[m].astype('datetime64[s]').astype('datetime64[M]'),return_inverse=True)
    Dc=np.stack([np.bincount(g,weights=Y),np.bincount(g,weights=~Y)],axis=1)
    rng=np.random.default_rng(20261215)
    ix=rng.integers(len(Dc),size=(2000,len(Dc)));ds=Dc[ix].sum(1)
    ix,ds=ix[(ds>0).all(1)],ds[(ds>0).all(1)]
    R={}
    for k,W in P.items():
        w=W[0][m];pred=W[1][m];hit=pred==Y;d=hit.astype(int)-hit0.astype(int)
        N=np.stack([np.bincount(g,weights=d*Y),np.bincount(g,weights=d*~Y)],axis=1)
        R[k]=dict(ba=float((hit[Y].mean()+hit[~Y].mean())/2),brier=float(np.square(w-Y).mean()),up_share=float(pred.mean()),
            fix=int(sum(d==1)),harm=int(sum(d==-1)),
            ci_pp=(100*np.quantile((N[ix].sum(1)/ds).mean(1),[.025,.975])).tolist())
    out[yr]=dict(n=len(Y),full63=int(sum(m&(ns==63)&(nd==63))),shift_median=float(np.median(s[m])),arms=R)
print(json.dumps(out,indent=2))

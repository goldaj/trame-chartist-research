from pathlib import Path
from hashlib import sha256
import json
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read
PIN="bb273834004f506bf31118474e2c64ed73900c22b7b6d1f8ac4737fecd27d1f3"
REF="2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383"

def gather(t,x,anchor):
    k=anchor[:,None]+tr.H1*np.arange(-47,1)
    j=np.minimum(np.searchsorted(t,k),len(t)-1)
    return x[j],(t[j]==k).all(1)

def cut(v,w,h):
    j=np.flatnonzero(np.abs(np.cumsum(v[:23]-w[:23]))>h)
    return int(j[0]+1) if h>0 and len(j) else 0
def shape(rows,k):
    def measure(a):
        return np.log(a[-1,3]/a[0,0]),np.log(a[:,1].max()/a[:,2].min())
    a,b=measure(rows[:k]);c,d=measure(rows[k:])
    return [a,c,b-d,a/k-c/(24-k)]

def token(rows):
    prev,day=rows[:24],rows[24:]
    o,c=np.log(rows[:,[0,3]]).T
    v=c[24:]-o[24:];w=c[:24]-o[:24]
    h=np.max(abs(np.cumsum(w))); k=cut(v,w,h); j=cut(v,w[::-1],h)
    g=[np.log(day[-1,3]/day[0,0]),np.log(day[:,1].max()/day[:,2].min()),
       np.log((1+sum(day[:,4]))/(1+sum(prev[:,4]))),float(bool(k and j)),h]
    return np.r_[g,shape(day,k),shape(day,12),shape(day,j)] if k and j else np.r_[g,np.zeros(12)]

def cert(lo,hi,excluded=-1):
    j=np.arange(lo.shape[1])
    L=np.where(j==excluded,np.inf,lo);H=np.where(j==excluded,-np.inf,hi)
    u=H==H.max(1,keepdims=True);d=L==L.min(1,keepdims=True)
    lo_min=np.where(d,j,24).min(1);lo_max=np.where(d,j,-1).max(1)
    hi_min=np.where(u,j,24).min(1);hi_max=np.where(u,j,-1).max(1)
    up=lo_max<hi_min;dn=hi_max<lo_min;assert not np.any(up&dn)
    return np.c_[up.astype(int)-dn,(np.where(up,hi_min-lo_max,0)-np.where(dn,lo_min-hi_max,0))/24,up|dn]
def erase(l,h):
    return np.stack([cert(l,h,k) for k in range(l.shape[1])],axis=1)
def main():
    l=np.array([[1,2,1.5],[1,2,3]])
    h=np.array([[2,10,5],[10,4,5]])
    np.testing.assert_array_equal(cert(l,h)[:,0],[1,0])
    assert erase(l,h)[0,0,0]==-1
    w=np.zeros(24);w[0]=1;v=np.zeros(24);v[2]=-1.5
    h=np.max(abs(np.cumsum(w)))
    assert cut(v,w,h)==3 and cut(v,w[::-1],h)==3
    v[3:]=75;assert cut(v,w,h)==3
    v[:]=0;v[0]=1.25
    assert cut(v,w,h)==0 and cut(v,w[::-1],h)==1
    f=Path("daily39/private_predictions.npz");assert sha256(f.read_bytes()).hexdigest()==REF
    with np.load(f) as z:t,y,p,q=[z[k] for k in ("t","y","prior","additive")]
    assert len(t)==1826 and t.max()<tr.END and np.all(t%tr.DAY==0)
    s,x=read("H1",Path("input"),tr.H1);i=np.searchsorted(s,tr.END);s,x=s[:i],x[:i]
    assert sha256(s.astype("<i8").tobytes()+x.astype("<f8").tobytes()).hexdigest()==PIN
    anchor=t-tr.DAY;A,ok=gather(s,x,anchor)
    assert (A[ok,:,4]>=0).all()
    for i in np.flatnonzero(ok)[::39]:
        j=np.searchsorted(s,anchor[i],side="right")
        a,k=gather(s[:j],x[:j],anchor[i:i+1]);assert k[0]
        np.testing.assert_array_equal(a[0],A[i])
        assert bool(gather(s[:j-1],x[:j-1],anchor[i:i+1])[1][0]) is False
    X=np.stack([token(a) if k else np.zeros(17) for a,k in zip(A,ok)])
    l,h=A[:,24:,2],A[:,24:,1]
    initial=cert(l,h);sens=erase(l,h);rolled=erase(np.roll(l,6,axis=1),np.roll(h,6,axis=1))
    core=X[:,:5]
    F=dict(common=core,full=np.c_[core,initial],erasure=np.c_[core,sens.mean(1)],rotation=np.c_[core,rolled.mean(1)])
    R={}
    for yr in (2020,2021):
        lo,hi=[int(np.datetime64(str(v),'s').astype(int)) for v in (yr,yr+1)]
        train=ok&(t<lo-20*tr.DAY);m=(t>=lo)&(t<hi);ev=m&ok
        yy=y[m];B=(q[m]>p[m])==yy
        _,g=np.unique(t[m].astype('datetime64[s]').astype('datetime64[M]'),return_inverse=True)
        N=np.c_[np.bincount(g,weights=yy),np.bincount(g,weights=~yy)]
        J=np.random.default_rng(20261215).integers(len(N),size=(1200,len(N)));Q=N[J].sum(1)
        P={"TWIN":q.copy()}
        for name,f in [('common',F['common'])]:
            w=q.copy();w[ev]=tr.fit(f,q,y,train,ev);P[name]=w
        scales={}
        for name,f in F.items():
            u0=f[train]; mu=u0.mean(0); sigma=u0.std(0); keep=sigma>=1e-6
            assert np.any(keep)
            u=(u0[:,keep]-mu[keep])/sigma[keep]
            v=(f[ev][:,keep]-mu[keep])/sigma[keep]
            np.testing.assert_allclose(u.std(0),1,atol=1e-12)
            b=np.linalg.solve(u.T@u/len(u)+.1*np.eye(u.shape[1]),u.T@(y[train]-q[train])/len(u))
            w=q.copy();w[ev]=np.clip(q[ev]+.5*(v@b),0,1);P[name+'_scaled']=w
            scales[name]=dict(fields=f.shape[1],floor=int(sum(sigma<1)),active_scaled=int(sum(keep)))
        def ci(a,b):
            d=a.astype(int)-b.astype(int)
            R=np.c_[np.bincount(g,weights=d*yy),np.bincount(g,weights=d*~yy)]
            return np.quantile(100*(R[J].sum(1)/Q).mean(1),[.025,.975]).tolist()
        scr={}
        H={k:(v[m]>p[m])==yy for k,v in P.items()}
        for k,v in P.items():
            h=H[k]
            scr[k]=dict(ba=float((h[yy].mean()+h[~yy].mean())/2),brier=float(np.square(v[m]-yy).mean()),
                repaired=int(sum(h&~B)),harmed=int(sum(~h&B)),different_direction_vs_common=int(sum(h!=H['common_scaled' if k.endswith('_scaled') else 'common'])),ci_twin=ci(h,B),ci_rotation=ci(h,H['rotation_scaled']),ci_reference_shape=ci(h,H['common_scaled' if k.endswith('_scaled') else 'common']))
        R[str(yr)]=dict(n=int(m.sum()),train=int(train.sum()),active=int(ev.sum()),
             full_certified=int(sum(ev&(initial[:,0]!=0))),erase_any_flip=int(sum(ev&((sens[:,:,0]*initial[:,0,None]<0).any(1)))),scales=scales,vs_no_erasure_flips=int(sum(H['erasure_scaled']!=H['full_scaled'])),scores=scr)
    assert abs(R['2020']['scores']['common_scaled']['ba']-.5975233144779086)<1e-12
    assert abs(R['2021']['scores']['common_scaled']['ba']-.543201345911194)<1e-12
    print(json.dumps(dict(source_pin=PIN,baseline_pin=REF,results=R),indent=2))
if __name__=="__main__":main()

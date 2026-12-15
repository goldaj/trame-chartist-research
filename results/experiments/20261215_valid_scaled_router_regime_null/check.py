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

def main():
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
    f=X[:,:5]
    born=np.zeros(len(t),bool);alt=q.copy();base=q>p
    def stamp(v):return int(np.datetime64(str(v),'s').astype(int))
    for yr in (2018,2019,2020,2021):
        lo,hi=stamp(yr),stamp(yr+1)
        train=ok&(t<lo-20*tr.DAY);ev=ok&(t>=lo)&(t<hi)
        z=f[train]; mu=z.mean(0); sig=z.std(0);keep=sig>=1e-6
        U=(z[:,keep]-mu[keep])/sig[keep];V=(f[ev][:,keep]-mu[keep])/sig[keep]
        beta=np.linalg.solve(U.T@U/len(U)+.1*np.eye(U.shape[1]),U.T@(y[train]-q[train])/len(U))
        alt[ev]=np.clip(q[ev]+.5*(V@beta),0,1);born[ev]=True
    other=alt>p
    dis=(base!=other)&born
    x=np.c_[abs(q-p),abs(alt-p),base.astype(float)]
    ret=np.log(A[:,:,3]/A[:,:,0]).reshape(-1,4,12)
    energy=np.abs(ret).reshape(-1,2,24).sum(2)
    g0=np.divide(energy[:,1]-energy[:,0],energy.sum(1),out=np.zeros(len(t)),where=energy.sum(1)>0)
    v=np.sign(ret.sum(2))
    g1=v[:,1]*v[:,2]-.5*(v[:,0]*v[:,1]+v[:,2]*v[:,3])
    z=np.c_[base.astype(float),g0,g1]
    res={}
    for yr in (2020,2021):
        lo,hi=stamp(yr),stamp(yr+1);m=(t>=lo)&(t<hi)
        train=dis&(t<lo-20*tr.DAY)
        assert train.any() and np.max(t[train])<lo-20*tr.DAY and np.min(t[train])>=stamp(2018)
        gain=(2*(other[train]==y[train]).astype(int)-1)
        U=x[train];mu=U.mean(0);sd=np.maximum(U.std(0),1e-6);U=(U-mu)/sd
        delta=np.linalg.solve(U.T@U/len(U)+.1*np.eye(U.shape[1]),U.T@(gain-gain.mean())/len(U))
        signal=gain.mean()+(x-mu)@ (delta/sd)
        yy=y[m];basehit=base[m]==yy
        _,g=np.unique(t[m].astype('datetime64[s]').astype('datetime64[M]'),return_inverse=True)
        N=np.c_[np.bincount(g,weights=yy),np.bincount(g,weights=~yy)]
        J=np.random.default_rng(20261215).integers(len(N),size=(1200,len(N)));Q=N[J].sum(1)
        Rz=z[train];zm=Rz.mean(0);zs=np.maximum(Rz.std(0),1e-6);Rz=(Rz-zm)/zs
        RR=np.linalg.inv(Rz.T@Rz/len(Rz)+.1*np.eye(Rz.shape[1]))@Rz.T/len(Rz)
        v0=(z-zm)/zs
        def logits(y0):return y0.mean()+v0@(RR@(y0-y0.mean()))
        reg=logits(gain)
        rows={}
        for name,sw in dict(twin=np.zeros(len(t),bool),normalized=born,frequency=dis&(gain.mean()>0),
            margin=dis&(x[:,1]>x[:,0]),router=dis&(signal>0),transitions=dis&(reg>0),oracle=dis&(other==y)).items():
            pp=np.where(sw,alt,q)[m];hit=(pp>p[m])==yy;d=hit.astype(int)-basehit
            R=np.c_[np.bincount(g,weights=d*yy),np.bincount(g,weights=d*~yy)]
            rows[name]=dict(ba=float((hit[yy].mean()+hit[~yy].mean())/2),
                brier=None if name=='oracle' else float(np.mean((pp-yy)**2)),
                flips=int((sw[m]&dis[m]).sum()),repaired=int(sum(d==1)),harmed=int(sum(d==-1)),
                ci=np.quantile(100*(R[J].sum(1)/Q).mean(1),[.025,.975]).tolist())
        assert abs(rows['normalized']['ba']-{2020:.5975233144779086,2021:.543201345911194}[yr])<1e-12
        mp=(t[train].astype('datetime64[s]').astype('datetime64[Y]').astype(int))*2+base[train]
        parts=[np.flatnonzero(mp==j) for j in np.unique(mp)]
        ii=np.flatnonzero(dis&m)
        k=rows['transitions']['flips'];rng=np.random.default_rng(20261215)
        assert k<=len(ii)
        def ba_for(s):
            sw=np.zeros(len(t),bool);sw[s]=True
            h=np.where(sw,other,base)[m]==yy
            return float((h[yy].mean()+h[~yy].mean())/2)
        null=[]
        for _ in range(256):
            sample=gain.copy()
            for u0 in parts:sample[u0]=rng.permutation(gain[u0])
            probs=logits(sample);pick=ii[np.argsort(-probs[ii],kind='stable')[:k]]
            null.append(ba_for(pick))
        assert abs(rows['router']['ba']-{2020:.5736278856443968,2021:.5569759057862165}[yr])<1e-12
        res[yr]=dict(null_ge=int(sum(a>=rows['transitions']['ba']-1e-12 for a in null)),null_median=float(np.median(null)),null_n=256,n=int(sum(m)),train_disagreements=int(sum(train)),train_favouring_normalized=int(sum(gain>0)),
            monitor_disagreements=int(sum(m&dis)),scores=rows)
    print(json.dumps(res,indent=2))
if __name__=="__main__":main()

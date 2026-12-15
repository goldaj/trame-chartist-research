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

def cut(v,b):
    a=np.flatnonzero(np.cumsum(v)>=b)
    return int(a[0]+1) if b>0 and len(a) and a[0]<23 else 0

def shape(rows,k):
    def measure(a):
        return np.log(a[-1,3]/a[0,0]),np.log(a[:,1].max()/a[:,2].min())
    a,b=measure(rows[:k]);c,d=measure(rows[k:])
    return [a,c,b-d,a/k-c/(24-k)]

def token(rows):
    prev,day=rows[:24],rows[24:]
    b=prev[:,4].sum()/2
    v=day[:,4];k=cut(v,b);j=cut(np.roll(v,12),b)
    g=[np.log(day[-1,3]/day[0,0]),np.log(day[:,1].max()/day[:,2].min()),
       np.log((1+sum(v))/(1+2*b)),float(bool(k)),k/24]
    return np.r_[g,shape(day,k),shape(day,12),shape(day,j)] if k and j else np.r_[g,np.zeros(12)]

def main():
    a=np.ones((48,5))*100
    a[24:,4]=0;a[26,4]=1400
    assert cut(a[24:,4],1200)==3
    assert cut(a[24:27,4],1200)==3
    assert cut(np.roll(a[24:,4],12),1200)==15
    a[26,3]=101;a[26,1]=101
    g=token(a);assert not np.array_equal(g[5:9],g[9:13])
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
    paired=np.array([bool(cut(a[24:,4],a[:24,4].sum()/2) and cut(np.roll(a[24:,4],12),a[:24,4].sum()/2)) if k else False for a,k in zip(A,ok)])
    F={'common':X[:,:5],'crossing':X[:,:9],'fixed':np.c_[X[:,:5],X[:,9:13]],
       'rolled':np.c_[X[:,:5],X[:,13:17]]}
    R={}
    for yr in (2020,2021):
        lo,hi=[int(np.datetime64(str(v),'s').astype(int)) for v in (yr,yr+1)]
        train=ok&(t<lo-20*tr.DAY);m=(t>=lo)&(t<hi);ev=m&ok
        yy=y[m];B=(q[m]>p[m])==yy
        _,g=np.unique(t[m].astype('datetime64[s]').astype('datetime64[M]'),return_inverse=True)
        N=np.c_[np.bincount(g,weights=yy),np.bincount(g,weights=~yy)]
        J=np.random.default_rng(20261215).integers(len(N),size=(1200,len(N)));Q=N[J].sum(1)
        P={"TWIN":q.copy()}
        for name,f in F.items():
            w=q.copy();w[ev]=tr.fit(f,q,y,train,ev);P[name]=w
        def ci(a,b):
            d=a.astype(int)-b.astype(int)
            R=np.c_[np.bincount(g,weights=d*yy),np.bincount(g,weights=d*~yy)]
            return np.quantile(100*(R[J].sum(1)/Q).mean(1),[.025,.975]).tolist()
        scr={}
        H={k:(v[m]>p[m])==yy for k,v in P.items()}
        for k,v in P.items():
            h=H[k]
            scr[k]=dict(ba=float((h[yy].mean()+h[~yy].mean())/2),brier=float(np.square(v[m]-yy).mean()),
                repaired=int(sum(h&~B)),harmed=int(sum(~h&B)),ci_twin=ci(h,B),ci_rolled=ci(h,H['rolled']))
        R[str(yr)]=dict(n=int(m.sum()),train=int(train.sum()),active=int(ev.sum()),
             crossed=int(sum(X[ev,3])),both_segmented=int(paired[ev].sum()),different_clock=int(sum(np.any(X[ev,5:9]!=X[ev,13:17],axis=1))),scores=scr)
    print(json.dumps(dict(source_pin=PIN,baseline_pin=REF,results=R),indent=2))
if __name__=="__main__":main()

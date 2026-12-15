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

def relation(L):
    d=np.diff(L,axis=1)
    lo,hi=d[:,:,0],d[:,:,1]
    direct=np.where((lo>0)&(hi>0),1,np.where((lo<0)&(hi<0),-1,0))
    scale=np.where((lo<0)&(hi>0),1,np.where((lo>0)&(hi<0),-1,0))
    return np.stack([direct,scale],axis=2).reshape(len(L),4)

def score(y,h):
    return float((h[y].mean()+h[~y].mean())*.5)

def main():
    g=np.array([[[0,5],[1,4],[0,6]],[[0,2],[3,5],[2,4]]],float)
    z=relation(g)
    np.testing.assert_array_equal(z,[[0,-1,0,1],[1,0,-1,0]])
    np.testing.assert_array_equal(relation(g+10),z)
    np.testing.assert_array_equal(relation(g[:,::-1]),-z.reshape(2,2,2)[:,::-1].reshape(2,4))
    f=Path("daily39/private_predictions.npz")
    assert sha256(f.read_bytes()).hexdigest()==REF
    with np.load(f) as z:t,y,p,q=[z[k] for k in ("t","y","prior","additive")]
    assert len(t)==1826 and t.max()<tr.END and np.all(t%tr.DAY==0)
    s,x=read("H1",Path("input"),tr.H1);i=np.searchsorted(s,tr.END);s,x=s[:i],x[:i]
    assert sha256(s.astype("<i8").tobytes()+x.astype("<f8").tobytes()).hexdigest()==PIN
    anchor=t-tr.DAY; A,ok=gather(s,x,anchor)
    assert (A[ok,:,4]>=0).all()
    for i in np.flatnonzero(ok)[::39]:
        j=np.searchsorted(s,anchor[i],side='right')
        a,k=gather(s[:j],x[:j],anchor[i:i+1]);assert k[0]
        np.testing.assert_array_equal(a[0],A[i])
        assert not gather(s[:j-1],x[:j-1],anchor[i:i+1])[1][0]
    A=A.copy();A[~ok]=1
    bars=A[:,24:]
    C=np.c_[np.log(bars[:,-1,3]/bars[:,0,0]),np.log(bars[:,:,1].max(1)/bars[:,:,2].min(1)),
            np.log((1+bars[:,:,4].sum(1))/(1+A[:,:24,4].sum(1)))]
    b=bars.reshape(len(t),3,8,bars.shape[-1])
    L=np.log(np.stack([b[:,:,:,2].min(2),b[:,:,:,1].max(2)],axis=2))
    E=relation(L)
    rev=relation(L[:,::-1])
    np.testing.assert_array_equal(rev,-E.reshape(len(t),2,2)[:,::-1].reshape(len(t),4))
    FS={'trunk':C,'grammar':np.c_[C,E],
      'continuous':np.c_[C,np.diff(L,axis=1).reshape(len(t),4)],'reverse':np.c_[C,rev]}
    state_classes=np.array([[0,0],[1,0],[-1,0],[0,1],[0,-1]])
    E2=E.reshape(len(t),2,2)
    bins=np.argmax((E2[:,:,None,:]==state_classes).all(3),axis=2)
    np.testing.assert_array_equal(state_classes[bins],E2)
    ID=5*bins[:,0]+bins[:,1]
    lut=np.array([a[0]*b[1]-a[1]*b[0] for a in state_classes for b in state_classes],float)
    R={}
    for yr in (2019,2020,2021):
        lo,hi=[int(np.datetime64(str(v),'s').astype(int)) for v in (yr,yr+1)]
        train=ok&(t<lo-20*tr.DAY);m=(t>=lo)&(t<hi);ev=m&ok
        yy=y[m];B=(q[m]>p[m])==yy
        _,g=np.unique(t[m].astype('datetime64[s]').astype('datetime64[M]'),return_inverse=True)
        N=np.c_[np.bincount(g,weights=yy),np.bincount(g,weights=~yy)]
        J=np.random.default_rng(20261215).integers(len(N),size=(1200,len(N)));Q=N[J].sum(1)
        P={"TWIN":q[m]}; freeze={}
        present=np.bincount(ID[train],minlength=25)>0
        hot=np.eye(25)[ID][:,present]
        Z=hot-hot[train].mean(0)
        Z[~present[ID]]=0
        training=Z[train]
        spatial=lut[present]; axis=spatial-spatial.mean()
        axis/=np.linalg.norm(axis)
        _,_,V=np.linalg.svd(training,full_matrices=False)
        _,_,Vpar=np.linalg.svd(training-np.outer(training@axis,axis),full_matrices=False)
        Q0=V[:4].T; Q1=np.c_[axis,Vpar[:3].T]
        diagnostics={}
        for name,Qx in [('pca',Q0),('oriented_pca',Q1)]:
            np.testing.assert_allclose(Qx.T@Qx,np.eye(4),atol=1e-12)
            piv=np.argmax(abs(Qx),axis=0)
            Qx=Qx*np.sign(Qx[piv,np.arange(4)])
            FS[name]=np.c_[C,Z@Qx]
            orient_error=np.sum(np.square(training@(spatial-Qx@(Qx.T@spatial))))
            diagnostics[name]=dict(variance_retained=float(np.sum((training@Qx)**2)/np.sum(training**2)),
                orientation_relative_sse=float(orient_error/np.sum((training@spatial)**2)),
                dims=Qx.shape[1],states_train=int(sum(present)),states_unseen_eval=int(sum(~present[ID[ev]])))
        for k,Z in FS.items():
            u0=Z[train]; mu=u0.mean(0); sigma=u0.std(0); keep=sigma>=1e-6
            assert np.any(keep)
            u=(u0[:,keep]-mu[keep])/sigma[keep]
            v=(Z[ev][:,keep]-mu[keep])/sigma[keep]
            b=np.linalg.solve(u.T@u/len(u)+.1*np.eye(u.shape[1]),u.T@(y[train]-q[train])/len(u))
            w=q.copy();w[ev]=np.clip(q[ev]+.5*(v@b),0,1);P[k]=w[m]
            freeze[k]={name:sha256(arr.tobytes()).hexdigest() for name,arr in
              [('coeff',b.astype('<f8')),('feature_train',u0.astype('<f8')),('cohort',t[train].astype('<i8'))]}
        np.testing.assert_allclose(P['grammar'],P['reverse'],atol=1e-13)
        H={k:(v>p[m])==yy for k,v in P.items()}
        def ci(a,b):
            d=a.astype(int)-b.astype(int)
            R=np.c_[np.bincount(g,weights=d*yy),np.bincount(g,weights=d*~yy)]
            return np.quantile(100*(R[J].sum(1)/Q).mean(1),[.025,.975]).tolist()
        scr={}
        for k,v in P.items():
            h=H[k]
            G=np.c_[np.bincount(g,weights=h*yy),np.bincount(g,weights=h*~yy)]
            lower=float(np.quantile((G[J].sum(1)/Q).mean(1),.05))
            scr[k]=dict(lower=lower,ba=score(yy,h),diff_trunk=int(sum(h!=H['trunk'])),brier=float(np.square(v-yy).mean()),
              repaired=int(sum(h&~B)),harmed=int(sum(~h&B)),ci_twin=ci(h,B),
              ci_grammar=ci(h,H['grammar']),diff_grammar=int(sum(h!=H['grammar'])))
        R[str(yr)]=dict(n=int(m.sum()),train=int(train.sum()),active=int(ev.sum()),scores=scr,freeze=freeze,pca=diagnostics,
          token_count=int(len(np.unique(E[ev],axis=0))), zero_margin_pairs=int(sum(np.any(E[ev]==0,axis=1))))
    print(json.dumps(dict(source_pin=PIN,baseline_pin=REF,results=R),indent=2))
if __name__=="__main__":main()

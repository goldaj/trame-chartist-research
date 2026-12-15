from pathlib import Path
import numpy as np
from hashlib import sha256
import json
from research.token_grammar.wickchoir import read
from research.token_grammar import triscope as tr
PINS=('bb273834004f506bf31118474e2c64ed73900c22b7b6d1f8ac4737fecd27d1f3',
      'ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546')
H=3600

def gather(s,x,o):
    h=o[:,None]+H*np.arange(-23,1)
    j=np.minimum(np.searchsorted(s,h),len(s)-1)
    return x[j],(s[j]==h).all(1)

def graph(a):
    rows,n=a.shape;count=np.zeros(rows);leng=count.copy();r=count.copy();bridge=count.copy()
    for i in range(n-2):
        peak=a[:,i+1].copy()
        for j in range(i+2,n):
            v=peak<np.minimum(a[:,i],a[:,j]);count+=v;leng+=v*(j-i)
            r+=v*(int(j>=n-8)-int(i>=n-8))
            if i<8 and j>=n-8:bridge+=v
            peak=np.maximum(peak,a[:,j])
    return np.c_[count/(23*22/2),leng/np.maximum(count,1)/23,r/23,bridge/64]

def grams(a):
    f=np.c_[a[:,-1]-a[:,0],np.ptp(a,axis=1),np.abs(np.diff(a,axis=1)).mean(1),a.std(1),
        (a[:,:-1]>a[:,-1,None]).mean(1)]
    b=a.copy();b[:,4:20]=b[:,4:20][:,::-1]
    np.testing.assert_equal(np.sort(a,axis=1),np.sort(b,axis=1))
    np.testing.assert_equal(a[:,[0,-1]],b[:,[0,-1]])
    return {'common':f,'geometry':np.c_[f,graph(a),graph(-a)],'reflection':np.c_[f,graph(b),graph(-b)]}

def main():
    a=np.array([[4,3,7,8,2,6,6,1,1,2,7,6,7,6,5,5,4,0,9,3,4,7,2,3]])
    g=grams(a)
    assert np.any(g['geometry'][:,5:]!=g['reflection'][:,5:])
    f=Path("exotic54/private_predictions.npz"); assert sha256(f.read_bytes()).hexdigest()==PINS[1]
    with np.load(f) as z:t,y,p,q=[z[k] for k in ('t','y','prior','cut')]
    assert len(t)==43800 and max(t)<tr.END
    s,x=read('H1',Path('input'),H);n=np.searchsorted(s,tr.END);s=s[:n];x=x[:n]
    assert sha256(s.astype('<i8').tobytes()+x.astype('<f8').tobytes()).hexdigest()==PINS[0]
    o=t-H;A,ok=gather(s,x[:,3],o)
    for i in np.flatnonzero(ok)[::729]:
        j=np.searchsorted(s,o[i],side='right')
        a,k=gather(s[:j],x[:j,3],o[i:i+1]);assert k[0]
        np.testing.assert_equal(a[0],A[i])
        assert not gather(s[:j-1],x[:j-1,3],o[i:i+1])[1][0]
    F=grams(np.log(A))
    R={}
    for yr in (2020,2021):
        lo,hi=[int(np.datetime64(str(v),'s').astype(int)) for v in (yr,yr+1)]
        T=ok&(t<lo-24*H);m=(o>=lo)&(t<hi);E=ok&m
        P={'CUT':q.copy()}
        for name,f in F.items():
            a=f[T];u=(f-a.mean(0))/np.maximum(a.std(0),1e-9)
            np.testing.assert_allclose(u[T].mean(0),0,atol=1e-7)
            w=q.copy();w[E]=tr.fit(u,q,y,T,E);P[name]=w
        z=y[m];B=(q[m]>p[m])==z
        _,g=np.unique(o[m]//604800,return_inverse=True)
        N=np.c_[np.bincount(g,weights=z),np.bincount(g,weights=~z)]
        J=np.random.default_rng(20261215).integers(len(N),size=(1200,len(N)));Q=N[J].sum(1)
        def ci(a,b):
            d=a.astype(int)-b.astype(int)
            S=np.c_[np.bincount(g,weights=d*z),np.bincount(g,weights=d*~z)]
            return np.quantile(100*(S[J].sum(1)/Q).mean(1),[.025,.975]).tolist()
        M={k:(w[m]>p[m])==z for k,w in P.items()}
        out={}
        for name,w in P.items():
            h=M[name]
            out[name]=dict(ba=float((h[z].mean()+h[~z].mean())/2),brier=float(np.square(w[m]-z).mean()),
              repair=int(sum(h&~B)),harm=int(sum(~h&B)),different_common=int(sum(h!=M['common'])),
              ci_cut=ci(h,B),ci_reflection=ci(h,M['reflection']),ci_common=ci(h,M['common']))
        R[str(yr)]=dict(n=int(m.sum()),train=int(T.sum()),active=int(E.sum()),
            changed_graph=int(sum(np.any(F['geometry'][E,5:]!=F['reflection'][E,5:],1))),scores=out)
    print(json.dumps(dict(pins=PINS,results=R),indent=2))
if __name__=="__main__":main()

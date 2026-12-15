from pathlib import Path
from hashlib import sha256
import json
from zipfile import ZipFile
import csv
import io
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

def release(folder):
    files=sorted(folder.glob("ETHBTC-1h-202[01]-*.zip.CHECKSUM"));assert len(files)==24
    assert sha256(b''.join(p.read_bytes() for p in files)).hexdigest()=="bfde2dc009fd0e9b4b305abb10094818c52aa548347160ee8a13bb14c870047f"
    T=[];X=[]; rejected=0
    for p in files:
        want,name=p.read_text().split();z=folder/name
        assert p.name==z.name+".CHECKSUM" and sha256(z.read_bytes()).hexdigest()==want
        with ZipFile(z) as f:
            names=f.namelist();assert len(names)==1 and names[0].endswith(".csv")
            for row in csv.reader(io.StringIO(f.read(names[0]).decode('ascii'))):
                a,b=int(row[0]),int(row[6])
                assert 1577836800000<=a<1640995200000 and a%3600000==0
                if b!=a+3599999:
                    rejected+=1; continue
                t=(b+1)//1000; v=float(row[4])
                if t<tr.END:
                    assert v>0 and np.isfinite(v)
                    T.append(t);X.append(np.log(v))
    T=np.array(T);assert np.all(np.diff(T)>0)
    return T,np.array(X),rejected
def get(t,x,points):
    j=np.minimum(np.searchsorted(t,points),len(t)-1)
    return x[j],(t[j]==points).all(1)
def hand(X):
    a,b=np.diff(X,axis=1).T
    v=abs(a)+abs(b)
    score=np.divide(np.minimum(abs(a),abs(b))*np.sign(b)*(a*b<0),v,out=np.zeros_like(v,dtype=float),where=v>0)
    return np.c_[a+b,score]
def main():
    np.testing.assert_array_equal(hand(np.array([[0,1,0],[0,1,2]])),[[0,-.5],[2,0]])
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
    rt,rx,rejected=release(Path('ethphase_sources'))
    a0=anchor[:,None]-tr.H1*np.array([36,24,12]); b0=a0-6*tr.H1
    assert np.all(a0<anchor[:,None]) and np.all(b0<a0)
    R0,G0=get(rt,rx,a0);R1,G1=get(rt,rx,b0);B0,G2=get(s,np.log(x[:,3]),a0)
    ok &= G0 & G1 & G2
    for ii in np.flatnonzero(ok)[::39]:
        j=np.searchsorted(rt,anchor[ii])
        rr,qq=get(rt[:j],rx[:j],a0[ii:ii+1])
        assert qq[0]; np.testing.assert_array_equal(R0[ii],rr[0])
    common=X[:,:5]
    F={'common':common,'ratio_total':np.c_[common,hand(R0)[:,:1]],
       'ratio_handoff':np.c_[common,hand(R0)],'ratio_early':np.c_[common,hand(R1)],'btc':np.c_[common,hand(B0)]}
    R={}
    for yr,lo0,hi0 in (('2020H2','2020-07-01','2021-01-01'),('2021','2021-01-01','2022-01-01')):
        lo,hi=[int(np.datetime64(v,'s').astype(int)) for v in (lo0,hi0)]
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
                repaired=int(sum(h&~B)),harmed=int(sum(~h&B)),different_direction_vs_common=int(sum(h!=H['common_scaled' if k.endswith('_scaled') else 'common'])),ci_twin=ci(h,B),ci_early=ci(h,H['ratio_early_scaled']),ci_reference_shape=ci(h,H['common_scaled' if k.endswith('_scaled') else 'common']))
        R[str(yr)]=dict(n=int(m.sum()),train=int(train.sum()),active=int(ev.sum()),
             ratio_crossings=int((hand(R0)[ev,1]!=0).sum()),archive_eligible_points=len(rt),archive_rejected_close=rejected,scales=scales,scores=scr)
    print(json.dumps(dict(source_pin=PIN,baseline_pin=REF,results=R),indent=2))
if __name__=="__main__":main()

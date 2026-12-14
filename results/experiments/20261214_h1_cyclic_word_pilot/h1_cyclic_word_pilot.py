from h1_surprise_carry_coverage import load
from pathlib import Path
import numpy as np
import sys, hashlib, json

def masks(R):
    S=np.where(R>5,2,np.where(R<-5,0,1))
    A,B=S[:,2:7],S[:,7:12]
    different=np.any(A!=B,axis=1)
    def orbit(C):
        return np.logical_or.reduce([np.all(np.roll(A,k,axis=1)==C,axis=1) for k in range(5)])
    return orbit(B)&different, np.all(np.sort(A)==np.sort(B),axis=1)&different,orbit(B[:,::-1])&different

def main(src,ref):
    Y0=np.array([[0,0,0,10,20,20,20,10,20,20,0,20],[0,0,0,10,20,20,20,0,10,20,20,20]])
    M=masks(Y0)
    assert M[0].tolist()==[True,False] and M[1].tolist()==[True,False]
    T,P=load(Path(src),2021)
    R=np.diff(P[:,4::5],axis=1,prepend=0)
    M=masks(R)
    for a,b in zip(M,masks(R[:211])):assert np.array_equal(a[:211],b)
    assert hashlib.sha256(Path(ref).read_bytes()).hexdigest()=='ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546'
    with np.load(ref,allow_pickle=False) as file:
        ts=file['t'].astype('int64')
        assert len(ts)==43800 and np.all(np.diff(ts)>0) and ts.max()<1640995200
        y=file['y'].astype(bool); p=file['cut']>file['prior']
    Z,i,j=np.intersect1d(ts-3600,(T+2)*3600,return_indices=True)
    assert np.all(Z-(T[j]+1)*3600==3600)
    Y=y[i]; P=p[i];ok=P==Y
    ww=.5/np.bincount(y.astype(int))[y.astype(int)]
    w=.5/np.bincount(Y.astype(int))[Y.astype(int)]
    G=np.unique(Z//86400,return_inverse=True)[1]
    den=np.stack([np.bincount(G,weights=Y==s) for s in (False,True)])
    boot=np.random.default_rng(20261214).integers(den.shape[1],size=(2048,den.shape[1]))
    def assess(m,v):
        m=m[j];v=v[j]
        d=(np.where(m&(v!=0),v>0,P)==Y).astype(int)-ok
        vs=np.stack([np.bincount(G,weights=d*(Y==s)) for s in (False,True)])
        return dict(tokens=int(m.sum()),votes=int((m&(v!=0)).sum()),repaired=int((d>0).sum()),harmed=int((d<0).sum()),
            ba=float(w@ok+(w@d)),global_oracle=float(ww@(p==y)+ww[i]@(m&~ok)),
            ci=np.quantile(.5*(vs[:,boot].sum(-1)/den[:,boot].sum(-1)).sum(axis=0),[.025,.975]).tolist())
    print(json.dumps(dict(n=len(i),cut=float(w@ok),rotation=assess(M[0],R[:,7:].sum(1)),
        histogram=assess(M[1],R[:,7:].sum(1)),mirror=assess(M[2],R[:,7:].sum(1)),last=assess(M[0],R[:,-1])),indent=2))
if __name__=='__main__':main(*sys.argv[1:])

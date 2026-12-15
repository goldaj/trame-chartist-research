from pathlib import Path
from hashlib import sha256
import json
import numpy as np
from research.token_grammar.wickchoir import read
H=3600
def stamp(y):return int(np.datetime64(str(y),'s').astype(int))
def channels(a):
    O=np.log(a[:,:,0]);C=np.log(a[:,:,3])
    g=O[:,1:]-C[:,:-1];r=C[:,1:]-O[:,1:]
    np.testing.assert_allclose(g+r,C[:,1:]-C[:,:-1],atol=1e-14)
    return g,r
def token(g,r):
    a=abs(g).sum(1);b=abs(r).sum(1)
    z=np.divide(a,a+b,out=np.zeros_like(a),where=a+b>0)
    return np.c_[g.sum(1),z,(np.sign(g)*np.sign(r)).mean(1),(np.sign(g[:,1:])*np.sign(r[:,:-1])).mean(1)]
def ba(y,hit):return 50*(hit[y].mean()+hit[~y].mean())
def ci(y,d,t):
    m=t.astype('datetime64[s]').astype('datetime64[M]')
    a=np.array([[((m==j)&y).sum(),((m==j)&~y).sum(),d[(m==j)&y].sum(),d[(m==j)&~y].sum()] for j in np.unique(m)])
    s=a[np.random.default_rng(20261212).integers(len(a),size=(2000,len(a)))].sum(1)
    return list(np.quantile(50*(s[:,2]/s[:,0]+s[:,3]/s[:,1]),[.025,.975]))
def go():
    a0=np.ones((2,3,5));a0[:,:,3]=[100,110,120];a0[0,:,0]=[100,100,110];a0[1,:,0]=[100,110,120]
    g,r=channels(a0)
    assert np.array_equal(g+r,np.tile((g+r)[0],(2,1))) and np.array_equal(token(g,r)[:,1],[0.,1.])
    c,a=read('H1',Path('input'),H)
    mask=c<stamp(2022); c,a=c[mask],a[mask]
    assert c.max()<stamp(2022)
    s=sha256(c.astype('<i8').tobytes()+a.astype('<f8').tobytes()).hexdigest()
    assert s=='bb273834004f506bf31118474e2c64ed73900c22b7b6d1f8ac4737fecd27d1f3'
    f=Path('exotic54/private_predictions.npz'); h=sha256(f.read_bytes()).hexdigest()
    assert h=='ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546'
    with np.load(f) as p:t,y,q,pr=[p[k] for k in ('t','y','cut','prior')]
    y=y.astype(bool); sel=t>=stamp(2017);t,y,q,pr=t[sel],y[sel],q[sel],pr[sel]
    assert len(t)==43800 and t.max()<stamp(2022)
    w=t[:,None]-H*np.arange(26,1,-1);assert np.all(w<t[:,None]-H)
    j=np.clip(np.searchsorted(c,w),0,len(c)-1)
    ok=(c[j]==w).all(1)&np.isfinite(a[j][:,:,[0,3]]).all((1,2))
    g,r=channels(a[j]);z=token(g,r)
    for k in np.flatnonzero(ok)[:16]:
        v=np.searchsorted(c,t[k]-H)
        if v<len(c):
            old=a[v,3]; a[v,3]*=10
            np.testing.assert_array_equal(token(*channels(a[j[k:k+1]])),z[k:k+1])
            a[v,3]=old
    mon=t>=stamp(2020);tr=ok&(t<stamp(2020)-H);base=q>pr
    out=dict(semantic_sha256=s,cut_sha256=h,train=int(tr.sum()),monitor=int(mon.sum()),monitor_complete=int((mon&ok).sum()),
             global_cut=float(ba(y,base==y)),nonzero_gap_hours=int((mon&ok&(z[:,1]>0)).sum()),median_gap_fraction=float(np.median(z[mon&ok,1])),scores={})
    for k,v in [('CUT',None),('gaps',z),('shift',token(np.roll(g,6,axis=1),r)),('swap',token(r,g))]:
        p=q.copy();led=0
        if v is not None:
            u=v[tr].mean(0);sd=np.maximum(v[tr].std(0),1e-10)
            A=(v[tr]-u)/sd
            b=np.linalg.solve(A.T@A/len(A)+.1*np.eye(A.shape[1]),A.T@(y[tr]-q[tr])/len(A))
            p[mon&ok]=np.clip(q[mon&ok]+.5*((v[mon&ok]-u)/sd)@b,0,1)
            led=int(((v[:,1]>0)&ok&mon).sum())
        h1=(p>pr)==y; d=h1.astype(int)-(base==y)
        out['scores'][k]=dict(ba=ba(y[mon],h1[mon]),brier=float(np.mean((p[mon]-y[mon])**2)),token_nonzero=led,
                    repaired=int((d[mon]==1).sum()),harmed=int((d[mon]==-1).sum()),ci=ci(y[mon],d[mon],t[mon]))
    print(json.dumps(out,indent=2))
if __name__=='__main__':go()

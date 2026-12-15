from pathlib import Path
from hashlib import sha256
import json
import numpy as np
from research.token_grammar.wickchoir import read
H=3600
def stamp(y):return int(np.datetime64(str(y),'s').astype(int))
def token(l,u,pair=False):
    a,b,c=l[:,:-2],l[:,1:-1],l[:,2:]
    A,B,C=u[:,:-2],u[:,1:-1],u[:,2:]
    up=A<b;down=B<a
    act=(C>=b)&(c<=B)
    if not pair:act&=(C>=a)&(c<=A)
    v=(up.astype(int)-down)*act
    last=np.max(np.where(v!=0,np.arange(v.shape[1])+1,0),axis=1)
    z=v[np.arange(len(v)),np.maximum(last-1,0)]
    return np.c_[(v!=0).mean(1),v.mean(1),z,last/v.shape[1]]
def ba(y,hit):return 50*(hit[y].mean()+hit[~y].mean())
def ci(y,d,t):
    m=t.astype('datetime64[s]').astype('datetime64[M]')
    a=np.array([[((m==j)&y).sum(),((m==j)&~y).sum(),d[(m==j)&y].sum(),d[(m==j)&~y].sum()] for j in np.unique(m)])
    s=a[np.random.default_rng(20261212).integers(len(a),size=(2000,len(a)))].sum(1)
    return list(np.quantile(50*(s[:,2]/s[:,0]+s[:,3]/s[:,1]),[.025,.975]))
def go():
    lo=np.array([[0,3,.5],[0,3,2]]); hi=np.array([[1,4,3.5],[1,4,3.5]])
    assert list(token(lo,hi)[:,2])==[1,0] and list(token(lo,hi,True)[:,2])==[1,1]
    assert list(token(-hi,-lo)[:,2])==[-1,0]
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
    w=t[:,None]-H*np.arange(9,1,-1);assert np.all(w<t[:,None]-H)
    j=np.clip(np.searchsorted(c,w),0,len(c)-1)
    ok=(c[j]==w).all(1);lo=a[j,2];hi=a[j,1]
    ok &= (np.isfinite(lo)&np.isfinite(hi)&(lo<=hi)&(lo>0)).all(1)
    z=token(lo,hi)
    for i in np.flatnonzero(ok)[:16]:
        k=np.searchsorted(c,t[i]-H)
        if k<len(c):
            old=a[k,1:3].copy(); a[k,1:3]*=10
            np.testing.assert_array_equal(token(a[j[i:i+1],2],a[j[i:i+1],1]),z[i:i+1])
            a[k,1:3]=old
    mon=t>=stamp(2020);tr=ok&(t<stamp(2020)-H);base=q>pr
    out=dict(semantic_sha256=s,cut_sha256=h,train=int(tr.sum()),monitor=int(mon.sum()),monitor_complete=int((mon&ok).sum()),
             global_cut=float(ba(y,base==y)),scores={})
    for k,v in [('CUT',None),('pont',z),('inverse',token(lo[:,::-1],hi[:,::-1])),('paire',token(lo,hi,True))]:
        p=q.copy();led=0
        if v is not None:
            u=v[tr].mean(0);sd=np.maximum(v[tr].std(0),1e-10)
            A=(v[tr]-u)/sd
            b=np.linalg.solve(A.T@A/len(A)+.1*np.eye(A.shape[1]),A.T@(y[tr]-q[tr])/len(A))
            p[mon&ok]=np.clip(q[mon&ok]+.5*((v[mon&ok]-u)/sd)@b,0,1)
            led=int(((v[:,0]>0)&ok&mon).sum())
        h1=(p>pr)==y; d=h1.astype(int)-(base==y)
        out['scores'][k]=dict(ba=ba(y[mon],h1[mon]),brier=float(np.mean((p[mon]-y[mon])**2)),token_nonzero=led,
                    repaired=int((d[mon]==1).sum()),harmed=int((d[mon]==-1).sum()),ci=ci(y[mon],d[mon],t[mon]))
    print(json.dumps(out,indent=2))
if __name__=='__main__':go()

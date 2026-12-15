from pathlib import Path
from hashlib import sha256
import json
import numpy as np
from research.token_grammar.wickchoir import read
H=3600
def stamp(y):return int(np.datetime64(str(y),'s').astype(int))
def rank(a,v):
    c=np.sort(a)
    return (np.searchsorted(c,v,'left')+np.searchsorted(c,v,'right'))/(2*len(c))
def token(z,tr,n,signed):
    F=[]
    for j in range(z.shape[1]):
        d=z[:,j];a=d[tr];K=(n-1)//2
        if j==3:
            y=np.minimum(n-1,np.floor(n*rank(a,d)))
        elif not ((a>0).any() and (a<0).any()):
            y=np.zeros(len(d))
        elif not signed:
            y=np.minimum(n-1,np.floor(n*rank(a,d)))
        else:
            y=np.zeros(len(d))
            for k in (-1,1):
                m=d*k>0
                y[m]=k*(1+np.minimum(K-1,np.floor(K*rank(abs(a[a*k>0]),abs(d[m])))))
            np.testing.assert_array_equal(np.sign(d),np.sign(y))
        F.append(y)
    return np.array(F).T
def ba(y,hit):return 50*(hit[y].mean()+hit[~y].mean())
def ci(y,d,t):
    m=t.astype('datetime64[s]').astype('datetime64[M]')
    a=np.array([[((m==j)&y).sum(),((m==j)&~y).sum(),d[(m==j)&y].sum(),d[(m==j)&~y].sum()] for j in np.unique(m)])
    s=a[np.random.default_rng(20261212).integers(len(a),size=(2000,len(a)))].sum(1)
    return list(np.quantile(50*(s[:,2]/s[:,0]+s[:,3]/s[:,1]),[.025,.975]))
def chord(step):
    path=np.cumsum(step,axis=1)
    d=path[:,:-1]-path[:,-1,None]*np.arange(1,24)/24
    j=np.abs(d)>1e-12
    first=np.where(j.any(1),np.sign(d[np.arange(len(d)),j.argmax(1)]),0.)
    return np.c_[d.mean(1),first]
def recur(x,y):
    sg=np.sign(x)*np.sign(y)
    d=np.maximum(abs(x),abs(y)).sum(1)
    n=(np.minimum(abs(x),abs(y))*sg).sum(1)
    z=np.divide(n,d,out=np.zeros(len(d)),where=d>0)
    return np.c_[sg.mean(1),z]
def knn(X,Y,z,K,block=64):
    W=np.square(X).sum(1)
    o=np.empty(len(z))
    for j in range(0,len(z),block):
        q=z[j:j+block]
        D=np.maximum(0,(np.square(q).sum(1)[:,None]+W[None,:])-2*(q@X.T))
        r=np.partition(D,K-1,axis=1)[:,K-1]
        for i,kth in enumerate(r):
            line=D[i]; strict=np.flatnonzero(line<kth)
            tie=np.flatnonzero(line==kth)[:K-len(strict)]
            chosen=np.r_[strict,tie]
            assert len(chosen)==K
            o[j+i]=np.mean(Y[chosen])
    return o
def varied(X,Y,z,day,K,limit=False,block=64):
    W=np.square(X).sum(1)
    out=np.empty(len(z));distinct=np.empty(len(z),int)
    starts=np.r_[0,np.flatnonzero(day[1:]!=day[:-1])+1]
    ends=np.r_[starts[1:],len(day)]
    assert np.all(np.diff(day)>=0)
    for j in range(0,len(z),block):
        q=z[j:j+block]
        D=np.maximum(0,(np.square(q).sum(1)[:,None]+W[None,:])-2*(q@X.T))
        E=np.minimum.reduceat(D,starts,axis=1) if limit else D
        r=np.partition(E,K-1,axis=1)[:,K-1]
        for i,kth in enumerate(r):
            line=E[i]; strict=np.flatnonzero(line<kth)
            tie=np.flatnonzero(line==kth)[:K-len(strict)]
            chosen=np.r_[strict,tie]
            if limit:
                inds=[starts[g]+np.argmin(D[i,starts[g]:ends[g]]) for g in chosen]
                assert np.all(D[i,inds]==line[chosen])
            else:inds=chosen
            out[j+i]=np.mean(Y[inds]);distinct[j+i]=len(np.unique(day[inds]))
    if limit:assert np.all(distinct==K)
    return out,distinct
def go():
    T=np.array([[-1.],[1.],[2.]])
    out=knn(T,np.array([2.,5.,8.]),np.array([[0.],[1.]]),1,block=1)
    np.testing.assert_array_equal(out,[2.,5.])
    np.testing.assert_allclose(out,knn(T,np.array([2.,5.,8.]),np.array([[0.],[1.]]),1))

    sample=np.array([[1.,-1.,1.,-2.]])
    np.testing.assert_array_equal(recur(sample,sample),[[1,1]])
    np.testing.assert_array_equal(recur(sample,-sample),[[-1,-1]])
    np.testing.assert_array_equal(recur(sample,sample*0),[[0,0]])
    np.testing.assert_array_equal(recur(sample,2*sample),recur(sample*3,6*sample))
    g=np.broadcast_to(np.array([-3,-1,0,1,3],float)[:,None],(5,5))
    lab=np.array([1,1,0,1,1],bool)
    np.testing.assert_array_equal(token(g,lab,5,True)[:,0],[-2,-1,0,1,2])
    np.testing.assert_array_equal(token(g,lab,9,True),token(g*14,lab,9,True))
    ladder=np.arange(25,dtype=float)[None,:]
    np.testing.assert_array_equal(chord(np.diff(ladder)),[[0,0]])
    v=np.diff(ladder**2)
    np.testing.assert_allclose(chord(v),chord(np.diff(ladder**2+45)))
    assert chord(v)[0,1]==-1
    assert chord(np.roll(v,12,axis=1))[0,1]==1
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
    w=t[:,None]-H*np.arange(50,1,-1);assert np.all(w<t[:,None]-H)
    j=np.clip(np.searchsorted(c,w),0,len(c)-1)
    ok=(c[j]==w).all(1)&np.isfinite(a[j][:,:,[3,4]]).all((1,2))
    def form(b):
        px=np.log(b[:,:,3])
        v=b[:,:,4]
        return np.c_[px[:,-1]-px[:,-2],px[:,-1]-px[:,-7],px[:,-1]-px[:,-25],
            abs(np.diff(px[:,-25:],axis=1)).sum(1),np.log1p(v[:,-24:].sum(1))-np.log1p(v[:,1:25].sum(1))]
    z=form(a[j])
    for n in np.flatnonzero(ok)[:16]:
        k=np.searchsorted(c,t[n]-H)
        if k<len(c):
            old=a[k,3]; a[k,3]*=10
            np.testing.assert_array_equal(form(a[j[n:n+1]]),z[n:n+1])
            a[k,3]=old
    mon=t>=stamp(2020);tr=ok&(t<stamp(2020)-H);base=q>pr
    out=dict(semantic_sha256=s,cut_sha256=h,train=int(tr.sum()),monitor=int(mon.sum()),
             monitor_complete=int((mon&ok).sum()),global_cut=float(ba(y,base==y)),scores={})
    F={'CUT':None,'continuous':z}
    for size in (5,9):
        for signed in (False,True):F[str(size)+('_signed' if signed else '_global')]=token(z,tr,size,signed)
    path=np.log(a[j][:,:,3])
    steps=np.diff(path[:,-25:],axis=1)
    earlier=np.diff(path[:,:25],axis=1)
    shifted=np.roll(earlier,12,axis=1)
    np.testing.assert_allclose(earlier[ok].sum(1),shifted[ok].sum(1),atol=1e-12)
    np.testing.assert_allclose(abs(earlier[ok]).sum(1),abs(shifted[ok]).sum(1),atol=1e-12)
    common=z[:,[2,3,4]]
    normal=recur(steps,earlier)
    permuted=recur(steps,shifted)
    F={'CUT':None,'common':common,'prior_returns':np.c_[common,earlier[:,-12:].sum(1),earlier.sum(1)],
       'aligned':np.c_[common,normal],'shift12':np.c_[common,permuted]}
    out['alignment_changes']=int((np.any(abs(normal-permuted)>1e-10,axis=1)&mon&ok).sum())
    for i in np.flatnonzero(ok)[:16]:
        k=np.searchsorted(c,t[i]-H)
        if k<len(c):
            old=a[k,3]; a[k,3]*=10
            px=np.log(a[j[i],3])
            np.testing.assert_allclose(recur(np.diff(px[-25:])[None],np.diff(px[:25])[None]),normal[i:i+1])
            a[k,3]=old
    F={'CUT':None,'free':F['aligned'],'one_day':F['aligned'],'one_day_shift':F['shift12']}
    example=np.array([[-1.],[1.],[2.]])
    np.testing.assert_array_equal(varied(example,np.array([2.,5.,8.]),np.array([[0.]]),np.arange(3),2,True)[0],
                                  varied(example,np.array([2.,5.,8.]),np.array([[0.]]),np.arange(3),2)[0])
    out['training_neighbor_dates']={}
    assert np.all(np.diff(t[tr])>0) and t[tr].max()<stamp(2020)-H
    HITS={}
    for k,v in F.items():
        p=q.copy()
        if v is not None:
            u=v[tr].mean(0);sd=np.maximum(v[tr].std(0),1e-10)
            A=(v[tr]-u)/sd
            E=(v[mon&ok]-u)/sd
            adjustment,nd=varied(A,y[tr]-q[tr],E,t[tr]//86400,24,limit=k!='free')
            out['training_neighbor_dates'][k]=dict(average=float(nd.mean()),quantiles=np.quantile(nd,[.1,.5,.9]).tolist(),
              fewer_than_24=int(sum(nd<24)))
            p[mon&ok]=np.clip(q[mon&ok]+.5*adjustment,0,1)
            assert np.all((p>=0)&(p<=1))
        HITS[k]=((p>pr)==y,p)
    for k,(h1,p) in HITS.items():
        ref=HITS['CUT'][0];d=h1.astype(int)-ref
        by={str(i):ba(y[(t>=stamp(i))&(t<stamp(i+1))],h1[(t>=stamp(i))&(t<stamp(i+1))]) for i in [2020,2021]}
        D=h1.astype(int)-HITS['free'][0] if k in ('one_day','one_day_shift') else None
        out['scores'][k]=dict(ba=ba(y[mon],h1[mon]),by=by,brier=float(np.mean((p[mon]-y[mon])**2)),
                    repaired=int((d[mon]==1).sum()),harmed=int((d[mon]==-1).sum()),ci=ci(y[mon],d[mon],t[mon]),
                    against_free=int((D[mon]!=0).sum()) if D is not None else None,
                    ci_same_budget=ci(y[mon],D[mon],t[mon]) if D is not None else None)
    assert abs(out['scores']['free']['ba']-54.2346573624609)<1e-10
    d=HITS['one_day'][0].astype(int)-HITS['one_day_shift'][0]
    out['one_day_vs_shift']={'changed':int((d[mon]!=0).sum()),'ci':ci(y[mon],d[mon],t[mon])}
    print(json.dumps(out,indent=2))
if __name__=='__main__':go()

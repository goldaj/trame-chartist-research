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
def clock(w):
    total=w.sum(1)
    first=(np.cumsum(w[:,::-1],axis=1)>=.25*total[:,None]).argmax(1)+1
    return np.where(total>0,np.clip(first,1,23),6)
def fields(px,common,k):
    total=px[:,-1]-px[:,0]
    last=px[:,-1]-px[np.arange(len(k)),24-k]
    return np.c_[common,last,last/k-(total-last)/(24-k)]
def go():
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
    path=np.log(a[j][:,-25:,3])
    steps=np.diff(path,axis=1)
    shifted=np.roll(steps,12,axis=1)
    np.testing.assert_allclose(steps[ok].sum(1),shifted[ok].sum(1),atol=1e-12)
    np.testing.assert_allclose(abs(steps[ok]).sum(1),abs(shifted[ok]).sum(1),atol=1e-12)
    common=z[:,[2,3,4]]
    normal=chord(steps)
    permuted=chord(shifted)
    F={'CUT':None,'common':common,'returns':z,'chord':np.c_[common,normal],'shift12':np.c_[common,permuted]}
    recent=path
    F['motion']=fields(recent,common,clock(abs(steps)))
    F['fixed']=fields(recent,common,np.full(len(t),6))
    out['order_changes']=int((np.any(abs(normal-permuted)>1e-10,axis=1)&mon&ok).sum())
    HITS={}
    for k,v in F.items():
        p=q.copy()
        if v is not None:
            u=v[tr].mean(0);sd=np.maximum(v[tr].std(0),1e-10)
            A=(v[tr]-u)/sd
            b=np.linalg.solve(A.T@A/len(A)+.1*np.eye(A.shape[1]),A.T@(y[tr]-q[tr])/len(A))
            p[mon&ok]=np.clip(q[mon&ok]+.5*((v[mon&ok]-u)/sd)@b,0,1)
        HITS[k]=((p>pr)==y,p)
    for k,(h1,p) in HITS.items():
        ref=HITS['CUT'][0];d=h1.astype(int)-ref
        by={str(i):ba(y[(t>=stamp(i))&(t<stamp(i+1))],h1[(t>=stamp(i))&(t<stamp(i+1))]) for i in [2020,2021]}
        D=h1.astype(int)-HITS['returns'][0] if k in ('chord','shift12') else None
        out['scores'][k]=dict(ba=ba(y[mon],h1[mon]),by=by,brier=float(np.mean((p[mon]-y[mon])**2)),
                    repaired=int((d[mon]==1).sum()),harmed=int((d[mon]==-1).sum()),ci=ci(y[mon],d[mon],t[mon]),
                    against_returns=int((D[mon]!=0).sum()) if D is not None else None,
                    ci_same_budget=ci(y[mon],D[mon],t[mon]) if D is not None else None)
    d=HITS['chord'][0].astype(int)-HITS['shift12'][0]
    out['paired_chord_shift']=dict(changed=int((d[mon]!=0).sum()),ci=ci(y[mon],d[mon],t[mon]))
    reference={'chord':55.1587038705734,'shift12':54.981545276248234,
     'motion':55.032299009771876,'fixed':54.99168233303704,'returns':55.0594395940348}
    for key,value in reference.items():assert abs(out['scores'][key]['ba']-value)<1e-10
    menus=[('chord','motion'),('chord','shift12'),('motion','fixed'),('returns','fixed')]
    results={}
    for yr in (None,2020,2021):
        chosen=mon if yr is None else mon&(t>=stamp(yr))&(t<stamp(yr+1))
        yy=y[chosen]
        threshold=pr[chosen]
        base=q[chosen]>threshold
        basegood=base==yy
        months=t[chosen].astype('datetime64[s]').astype('datetime64[M]')
        masks=np.asarray([months==k for k in np.unique(months)])
        counts=np.c_[(masks&yy).sum(1),(masks&~yy).sum(1)]
        J=np.random.default_rng(20261215).integers(len(counts),size=(1200,len(counts)))
        denom=counts[J].sum(1)
        result={}
        for A,B in menus:
            pa=HITS[A][1][chosen];pb=HITS[B][1][chosen]
            a=pa>threshold;b=pb>threshold
            ha=a==yy;hb=b==yy
            ua=ha&~basegood;ub=hb&~basegood
            use=(a==b)&(a!=base)
            p0=np.where(use,.5*(pa+pb),q[chosen])
            h=(p0>threshold)==yy
            np.testing.assert_array_equal(h,np.where(use,ha,basegood))
            correct=np.c_[(masks&yy&h).sum(1),(masks&~yy&h).sum(1)]
            result[A+'+'+B]=dict(oracle=ba(yy,basegood|ha|hb),a_own=int(sum(ua&~ub)),
                b_own=int(sum(ub&~ua)),shared=int(sum(ua&ub)),disagree=int(sum(a!=b)),
                switch=int(sum(use)),score=ba(yy,h),brier=float(np.square(p0-yy).mean()),
                lower=float(np.quantile(50*(correct[J].sum(1)/denom).sum(1),.05)),
                repaired=int(sum(h&~basegood)),harmed=int(sum(~h&basegood)))
        results[str(yr)]=dict(n=int(sum(chosen)),reference=ba(yy,basegood),menus=result)
    out['menu_results']=results
    print(json.dumps(out,indent=2))
if __name__=='__main__':go()

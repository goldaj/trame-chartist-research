import json
from functools import lru_cache
from hashlib import sha256
from pathlib import Path
import numpy as np
from scipy.special import expit,logit
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler
from research.s3r_d1.compass_d1 import daily,cohort,DAY,END
from research.s3r_d1.twin import encode
from research.token_grammar.wickchoir import read
from research.trame_parallel.valid_midnight_marker import check_midnight


H=3600
TRAIN_END=1483228800
def fit(a,y):
    norm=np.maximum(1,a.std(axis=0))
    mean=a.mean(axis=0)
    x=np.c_[np.ones(len(a)),(a-mean)/norm]
    w=np.linalg.solve(x.T@x/len(y)+np.diag([0]+[.1]*a.shape[1]), x.T@y/len(y))
    return dict(mean=mean,norm=norm,weights=w,prior=float(y.mean()))
def predict(f,model):
    return np.clip(np.c_[np.ones(len(f)),(f-model['mean'])/model['norm']]@model['weights'],0,1)
def bootstrap(target,y,hit):
    _,g=np.unique((target-DAY).astype('datetime64[s]').astype('datetime64[M]'),return_inverse=True)
    stats=np.asarray([np.stack([np.bincount(g,weights=h&~y),np.bincount(g,weights=h&y)],1) for h in hit])
    den=np.stack([np.bincount(g,weights=~y),np.bincount(g,weights=y)],1)
    ix=np.random.default_rng(20261212).integers(len(den),size=(2000,len(den)))
    b=(stats[:,ix,:].sum(2)/den[ix].sum(1)[None,:,:]).mean(-1)
    return {f'{i}-{j}':np.quantile(b[i]-b[j],[.025,.975]).tolist() for i,j in [(1,0),(2,0),(3,0),(4,0),(4,1),(4,2),(4,3)]}
def letter(w):
    votes=np.cumsum(w)
    k=np.flatnonzero(w*votes<=-6)
    return (0.,0.,0.) if not len(k) else (1.,(int(k[0])+1)/24,float(w[k[0]]))

@lru_cache(maxsize=None)
def calc_prob(hist,last,runs):
    L=(-1,0,1)
    c=list(hist);c[last]-=1; assert c[last]>=0
    start=c[2]-c[0]
    @lru_cache(maxsize=None)
    def walk(c,prev,left):
        if left<0 or left>sum(c)+1:return (0,0)
        v=start-(c[2]-c[0])
        if not any(c):
            if left!=int(prev!=last):return (0,0)
            return 1,int(L[last]*(v+L[last])<=-6)
        a=b=0
        for j,n in enumerate(c):
            if not n:continue
            u=list(c);u[j]-=1
            q,p=walk(tuple(u),j,left-int(j!=prev));a+=q
            b+=q if L[j]*(v+L[j])<=-6 else p
        return a,b
    a,b=walk(tuple(c),-1,runs)
    assert a
    return b/a
def features(p,i):
    a=p[i-1,-1,None];w=np.sign(p[i]-a).astype(int)
    up=(w==1).sum(axis=1);dn=(w==-1).sum(axis=1)
    runs=1+np.count_nonzero(w[:,1:]!=w[:,:-1],axis=1)
    event=np.array([letter(x)[0] for x in w])
    prob=np.array([calc_prob((int(n),24-int(n)-int(q),int(q)),int(f+1),int(g))
                   for n,q,f,g in zip(dn,up,w[:,-1],runs)])
    assert not np.any((prob==0)&(event==1)) and not np.any((prob==1)&(event==0))
    base=np.c_[w[:,-1],up/24,dn/24,runs/24]
    return [base,np.c_[base,event],np.c_[base,prob],np.c_[base,event-prob]],event,prob
if __name__=='__main__':
    check_midnight(1577836800)
    assert calc_prob((12,0,12),0,6)==1530/3025
    w=np.r_[np.ones(12),-np.ones(12)];v=np.tile([1,-1],12)
    np.testing.assert_array_equal(np.sort(w),np.sort(v))
    assert w[-1]==v[-1] and letter(w)[0]==1 and letter(v)[0]==0
    q=np.stack([np.ones(24)*100,100+w])
    for x,z in zip(features(q,np.array([1]))[0],features(q*7,np.array([1]))[0]):
        np.testing.assert_array_equal(x,z)
    t,a=read('H1',Path('input'),H)
    cap=int(np.searchsorted(t,END));t,a=t[:cap],a[:cap]
    pin=sha256(t.astype('<i8').tobytes()+a.astype('<f8').tobytes()).hexdigest()
    assert pin=='bb273834004f506bf31118474e2c64ed73900c22b7b6d1f8ac4737fecd27d1f3'
    td,p=daily(t-H,a[:,3]);tv,v=daily(t-H,a[:,4])
    np.testing.assert_array_equal(td,tv)
    i=cohort(td);target=td[i+1];y=p[i+1,-1]>p[i,-1];origin=td[i]
    np.testing.assert_array_equal(origin+DAY,target)
    assert np.all(origin%DAY==0) and target.max()<END
    F,C,R=features(p,i)
    keep=np.ones(len(i),dtype=bool)
    mid=len(origin)//2
    P,_,_=features(p[:i[mid-1]+1],i[:mid])
    for u,vv in zip(F,P): np.testing.assert_array_equal(u[:mid],vv)
    full=encode(td,p,i,v)['additive']
    mon=target>=TRAIN_END
    quote=[];prior=[]
    for yr in range(2017,2022):
        s=int(np.datetime64(str(yr),'s').astype(int));e=int(np.datetime64(str(yr+1),'s').astype(int))
        tr=target<s-20*DAY;va=(s<=target)&(target<e)
        model=fit(full[tr],y[tr])
        quote.extend(predict(full[va],model))
        prior.extend([model['prior']]*int(va.sum()))
    ymon=y[mon];q=np.asarray(quote);prior=np.asarray(prior)
    weight=np.where(ymon,.5/ymon.sum(),.5/(~ymon).sum())
    assert len(ymon)==1826 and abs(weight@((q>prior)==ymon)-.54521)<1e-5
    outputs=[q]
    tr=(target<TRAIN_END-20*DAY)&keep
    has=keep[mon]
    for f in F:
        train=f[tr];val=f[mon][has]
        scl=StandardScaler().fit(train)
        lr=LogisticRegression(C=.1,max_iter=300,tol=1e-10).fit(scl.transform(train),y[tr])
        bump=np.clip(lr.decision_function(scl.transform(val))-lr.intercept_[0],-1,1)*.25
        g=q.copy();g[has]=expit(logit(q[has])+bump)
        outputs.append(g)
    h=(np.asarray(outputs)>prior)==ymon
    out={n:{'BA':float(weight@g),'Brier':float(np.mean((prob-ymon)**2)),
            'fixes':int((~h[0]&g).sum()),'harms':int((h[0]&~g).sum())}
          for n,prob,g in zip(('TWIN','static','event','expectation','residual'),outputs,h)}
    print(json.dumps(dict(metrics=out,CI=bootstrap(target[mon],ymon,h),
       n=len(ymon),matched=int(has.sum()),ntrain=int(tr.sum()),sha=pin,closures=int(C[mon].sum()),prob_mean=float(R[mon].mean()),deterministic=int(((R[mon]==0)|(R[mon]==1)).sum()),changed=int((h[2]!=h[4]).sum())),sort_keys=True))

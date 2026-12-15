from pathlib import Path
from hashlib import sha1,sha256
import sys,json
import numpy as np
def stamp(y):
    return int(np.datetime64(str(y),'s').astype('int64'))
def sig(x):return 1/(1+np.exp(-np.clip(x,-30,30)))
def fit(z,y,train,test):
    A=z[train]; u=A.mean(0);v=np.maximum(A.std(0),1e-8)
    X=np.c_[np.ones(len(z)),np.clip((z-u)/v,-4,4)]
    X0=X[train];Y=y[train]
    weights=np.where(Y,.5/Y.mean(),.5/(~Y).mean())
    w=np.zeros(X0.shape[1])
    for _ in range(100):
        grad=X0.T@((sig(X0@w)-Y)*weights)/len(Y)
        w-=.25*(grad+.01*np.r_[0,w[1:]])
    return sig(X[test]@w)
def features(t, a, adaptive):
    nn=len(t); out=np.full((nn,6),np.nan)
    lr=np.log(a[:,3]/a[:,0]); v=a[:,4]; dy=(t-1)//86400
    active=False
    for i in range(nn):
        if i==0 or dy[i]!=dy[i-1]:
            active=i>=24 and t[i]-t[i-24]==86400 and np.all(np.diff(t[i-24:i+1])==3600) and np.all(np.isfinite(v[i-24:i])) and bool(np.all(v[i-24:i]>=0))
            b=2*np.median(v[i-24:i]) if active else 0
            active=active and b>0
            last=None; begin=i
        if not active:continue
        if t[i]-t[i-1]!=3600 or not np.isfinite(lr[i]+v[i]) or v[i]<0:
            active=False
            continue
        if i==begin:
            threshold=np.clip(v[i-2:i].sum(),b*.5,b*2) if adaptive else b
            mass=net=walk=0.
        mass+=v[i]; net+=lr[i];walk+=abs(lr[i])
        if mass>=threshold:
            last=(i,i-begin+1,net,net/max(walk,1e-12),mass/threshold)
            begin=i+1
        if last is not None:
            out[i]=[last[1],i-last[0],i-begin+1,*last[2:]]
    return out
def run(ns,c,a,start):
    t,h,y,q,p,test,ok,train,F,amp,valid=ns['load_all']('H1',c,a)
    X,Y=[features(c,a,k) for k in (False,True)]
    j0=np.searchsorted(c,t-h,side='left')-1
    assert np.all(c[j0]<t-h)
    j=np.maximum(j0,0)
    changed=a.copy(); mid=len(c)//2;changed[mid:,4]*=3
    for k,raw in ((False,X),(True,Y)): np.testing.assert_array_equal(features(c,changed,k)[:mid],raw[:mid])
    X,Y=X[j],Y[j]
    keep=(j0>=0)&(c[j]==t-2*h)&np.isfinite(X).all(1)&np.isfinite(Y).all(1)
    train&=(t>=stamp(start-1))&(t<stamp(start)-h)&valid&keep
    test&=valid
    yy=y[test]; res={}; hit={}
    pb=t[test].astype('datetime64[s]').astype('datetime64[M]')
    B=np.asarray([pb==m for m in np.unique(pb)],dtype=int)
    J=np.random.default_rng(20261215).integers(len(B),size=(2000,len(B)))
    base=q[test]>p[test]
    def score(names, probs, votes):
        hits=(votes==yy)
        hit[names]=hits
        res[names]=dict(BA=float(50*(hits[yy].mean()+hits[~yy].mean())),Brier=float(np.mean((probs-yy)**2)),changed=int(np.sum(votes!=base)))
    score('CUT',q[test],base)
    for name,z in [('margin',(q-p)[:,None]),('adaptive_clock',np.c_[q-p,Y[:,:3]]),('fixed_full',np.c_[q-p,X]),('adaptive_full',np.c_[q-p,Y])]:
        z=np.where(np.isfinite(z),z,0)
        pr=fit(z,y,train,test)
        score(name,np.where(keep[test],pr,q[test]),np.where(keep[test],pr>.5,base))
    for k in ('CUT','margin','adaptive_clock','fixed_full'):
        d=hit['adaptive_full'].astype(int)-hit[k]
        dd=50*((B@(d*yy))[J].sum(1)/(B@yy)[J].sum(1)+(B@(d*~yy))[J].sum(1)/(B@~yy)[J].sum(1))
        res['adaptive_vs_'+k]=dict(BA_points=res['adaptive_full']['BA']-res[k]['BA'],CI=np.quantile(dd,[.025,.975]).tolist())
    Bs=hit['CUT']
    def points(x):
        return float(50*(x[yy].mean()+x[~yy].mean()))
    K=['adaptive_clock','fixed_full','adaptive_full']
    repair=np.stack([hit[k]&~Bs for k in K])
    flips=np.stack([hit[k]!=Bs for k in K])
    marginal=hit['margin']&~Bs
    U=repair.any(0)
    res['oracle']=dict(score=points(Bs|U),union=int(U.sum()),extra_beyond_margin=int((U&~marginal).sum()),extra_points=points(U&~marginal),
                      unique={k:int((repair[i]&(repair.sum(0)==1)).sum()) for i,k in enumerate(K)},
                      repairs={k:int(repair[i].sum()) for i,k in enumerate(K)})
    for name,F in [('two_votes',flips.sum(0)>=2),('both_content_not_margin',flips[1]&flips[2]&(hit['margin']==Bs))]:
        E=Bs^F; d=E.astype(int)-Bs.astype(int)
        dd=50*((B@(d*yy))[J].sum(1)/(B@yy)[J].sum(1)+(B@(d*~yy))[J].sum(1)/(B@~yy)[J].sum(1))
        res[name]=dict(BA=points(E), CI=np.quantile(dd,[.025,.975]).tolist(),changed=int(F.sum()),
                       repair=int((F&~Bs).sum()),harm=int((F&Bs).sum()))
    return dict(n=int(sum(test)),covered=int(sum(test&keep)),train=int(sum(train)),result=res)
def main():
    f=Path(sys.argv[1]).read_bytes()
    assert sha1(f'blob {len(f)}\0'.encode()+f).hexdigest()=='10c6180e85ec6d893f128f902da9568d4825835b'
    ns={'__name__':'__library__'};exec(f,ns)
    c,a=ns['read']('H1',Path('input'),3600);assert np.all(c<=stamp(2022))
    k=c<stamp(2022);c,a=c[k],a[k]
    assert sha256(c.astype('<i8').tobytes()+a.astype('<f8').tobytes()).hexdigest()==ns['PIN']
    out={}
    for s in (2018,2020):
        b={'__name__':'__library__'};exec(f,b)
        b.update(START=stamp(s),END=stamp(s+2))
        k=c<b['END']
        out[str(s)]=run(b,c[k],a[k],s)
    print(json.dumps(out,indent=2))
if __name__=='__main__':main()

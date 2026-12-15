from pathlib import Path
from hashlib import sha256
from collections import deque
import json
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read
H=3600
DAY=24*H
START=1577836800
END=1640995200
PIN="bb273834004f506bf31118474e2c64ed73900c22b7b6d1f8ac4737fecd27d1f3"
PINS={"H1":"ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546",
      "D1":"2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383"}
MODES=("frozen","expand","roll","expand_guard")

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
def clock(w):
    total=w.sum(1)
    first=(np.cumsum(w[:,::-1],axis=1)>=.25*total[:,None]).argmax(1)+1
    return np.where(total>0,np.clip(first,1,23),6)
def fields(px,common,k):
    total=px[:,-1]-px[:,0]
    last=px[:,-1]-px[np.arange(len(k)),24-k]
    return np.c_[common,last,last/k-(total-last)/(24-k)]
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

def ranks(a,x):
    g=np.sort(a)
    return (np.searchsorted(g,x,'left')+np.searchsorted(g,x,'right'))/(2*len(g))

def relation(L):
    d=np.diff(L,axis=1)
    lo,hi=d[:,:,0],d[:,:,1]
    direct=np.where((lo>0)&(hi>0),1,np.where((lo<0)&(hi<0),-1,0))
    scale=np.where((lo<0)&(hi>0),1,np.where((lo>0)&(hi<0),-1,0))
    return np.stack([direct,scale],axis=2).reshape(len(L),4)


def exact(t, points):
    j=np.clip(np.searchsorted(t,points),0,len(t)-1)
    return j,t[j]==points

def load_all(which,c,a):
    h=H if which=="H1" else DAY
    f=Path("exotic54/private_predictions.npz" if which=="H1" else "daily39/private_predictions.npz")
    assert sha256(f.read_bytes()).hexdigest()==PINS[which]
    with np.load(f) as z:
        t,y,q,p=[z[k] for k in ('t','y','cut' if which=="H1" else 'additive','prior')]
    y=y.astype(bool); m0=(t>=1483228800)&(t<END);t,y,q,p=t[m0],y[m0],q[m0],p[m0]
    assert np.all(np.diff(t)>0)
    origin=t-h; test=t>=START
    if which=="H1":
        w=t[:,None]-H*np.arange(50,1,-1)
        j,v=exact(c,w); ok=v.all(1)&np.isfinite(a[j][:,:,[3,4]]).all((1,2))
        assert np.all(w < origin[:,None])
        bars=a[j]; path=np.log(bars[:,:,3]); volume=bars[:,:,4]
        last=path[:,-25:];steps=np.diff(last,axis=1);earlier=np.diff(path[:,:25],axis=1)
        C=np.c_[last[:,-1]-last[:,0],abs(steps).sum(1),
                np.log1p(volume[:,-24:].sum(1))-np.log1p(volume[:,1:25].sum(1))]
        F={'recurrence':np.c_[C,recur(steps,earlier)],'chord':np.c_[C,chord(steps)],'motion':fields(last,C,clock(abs(steps)))}
        trn=ok&(t<START-H)
    else:
        A,ok=gather(c,a,origin)
        for k in np.flatnonzero(ok)[::39]:
            j=np.searchsorted(c,origin[k],side='right')
            R,ok0=gather(c[:j],a[:j],origin[k:k+1]);assert ok0[0]
            np.testing.assert_array_equal(R[0],A[k])
        A=A.copy();A[~ok]=1;bars=A[:,24:]
        simple=np.c_[np.log(bars[:,-1,3]/bars[:,0,0]),np.log(bars[:,:,1].max(1)/bars[:,:,2].min(1)),
                      np.log((1+bars[:,:,4].sum(1))/(1+A[:,:24,4].sum(1)))]
        b=bars.reshape(len(t),3,8,bars.shape[-1])
        L=np.log(np.stack([b[:,:,:,2].min(2),b[:,:,:,1].max(2)],axis=2))
        f=np.stack([token(z) if k else np.zeros(17) for z,k in zip(A,ok)])[:,:5]
        trn=ok&(t<START-20*DAY)
        rank=np.stack([ranks(x[trn],x) for x in f.T],axis=1)
        g=np.minimum(np.floor(9*rank),8)
        col=f[:,2];g[:,2]=0
        for sign in (-1,1):
            good=col*sign>0
            aa=abs(col[trn&good]);assert len(aa)
            g[good,2]=sign*(1+np.minimum(np.floor(4*ranks(aa,abs(col[good]))),3))
        F={'trunk':simple,'intervals':np.c_[simple,relation(L)],'signed_volume':g}
    idx,ok_cl=exact(c,np.c_[t-h,t])
    amp=np.abs(np.diff(np.log(a[idx,3]),axis=1)[:,0])
    amp_ok=ok_cl.all(1)
    return t,h,y,q,p,test,ok,trn,F,amp,amp_ok

def stream(t,h,r,base,X,trn,test,valid,mode):
    sel=np.flatnonzero(test); T=np.flatnonzero(trn);Q=deque(T)
    A=X[T].T@X[T];b=X[T].T@r[T]
    I=np.eye(X.shape[1]);add=0;states=base.copy()
    assert not np.any(test&trn) and t[T].max() < t[sel].min()-h
    ptr=0
    for i, j in enumerate(sel):
        limit=t[j]-h-(h if mode=='expand_guard' else 0)
        if mode!='frozen':
            while ptr < i and t[sel[ptr]]<=limit:
                k=sel[ptr];ptr+=1
                assert k<j and t[k]<=limit
                if not valid[k]:continue
                a0=X[k];A+=np.outer(a0,a0);b+=a0*r[k];Q.append(k);add+=1
                if mode=='roll':
                    u=Q.popleft();a0=X[u];A-=np.outer(a0,a0);b-=a0*r[u]
        if valid[j]:
            A2=A+.1*len(Q)*I
            states[j]=np.clip(base[j]+.5*(X[j]@np.linalg.solve(A2,b)),0,1)
        if i in (0,len(sel)//2,len(sel)-1):
            c0=np.array(Q)
            np.testing.assert_allclose(X[c0].T@X[c0],A,rtol=1e-10,atol=1e-8)
            np.testing.assert_allclose(X[c0].T@r[c0],b,rtol=1e-10,atol=1e-8)
            assert c0.max()<j and t[c0].max()<=t[j]-h
    return states,add

def token_probs(t,h,token,valid,initial,test,mode):
    j,seen=exact(t,t-h); row=np.where(seen&valid[j],token[j],4)
    T=np.flatnonzero(initial&valid)
    nt=np.ones((5,4),int);np.add.at(nt,(row[T],token[T]),1)
    memory=deque(T);sel=np.flatnonzero(test);pi=np.repeat(.25,len(t)*4).reshape(-1,4)
    ptr=0;added=0
    for i,j in enumerate(sel):
        limit=t[j]-h-(h if mode=='expand_guard' else 0)
        if mode!='frozen':
            while ptr<i and t[sel[ptr]]<=limit:
                k=sel[ptr];ptr+=1;assert k<j and t[k]<=limit
                if not valid[k]:continue
                nt[row[k],token[k]]+=1;memory.append(k);added+=1
                if mode=='roll':
                    z=memory.popleft();nt[row[z],token[z]]-=1
        pi[j]=nt[row[j]]/nt[row[j]].sum()
        if i in (0,len(sel)//2,len(sel)-1):
            C=np.ones((5,4),int);u=np.array(memory)
            np.add.at(C,(row[u],token[u]),1);np.testing.assert_array_equal(nt,C)
            assert u.max()<j and t[u].max()<=t[j]-h
    return pi,added

def prequential_selftest():
    h=1;t=np.arange(1,13);X=np.c_[np.ones(12),np.arange(12.)/10]
    trn=(t<=4);test=t>=7;ok=np.ones(12,bool);q=np.full(12,.4)
    y=(t%2==0).astype(float);z=y.copy();z[8]=1-z[8]
    for mode in ('expand','roll','expand_guard'):
        a,n=stream(t,h,y-q,q,X,trn,test,ok,mode)
        b,_=stream(t,h,z-q,q,X,trn,test,ok,mode)
        cut=10 if mode=='expand_guard' else 9
        np.testing.assert_array_equal(a[:cut],b[:cut])
        assert n in (4,5) and np.any(a[cut:]!=b[cut:])
    token=((t//2)%4).astype(int);changed=token.copy();changed[8]=(changed[8]+1)%4
    a,_=token_probs(t,h,token,ok,trn,test,'expand')
    b,_=token_probs(t,h,changed,ok,trn,test,'expand')
    np.testing.assert_array_equal(a[:9],b[:9])

def evaluate(which,c,a):
    t,h,y,q,p,test,ok,trn,F,amp,ao=load_all(which,c,a)
    monitor={}
    pred={}
    for name,Z in F.items():
        tc=Z[trn];mu=tc.mean(0);sd=tc.std(0);kept=sd>1e-6
        X=(Z[:,kept]-mu[kept])/sd[kept]
        Y={}
        for mode in MODES:Y[mode]=stream(t,h,y.astype(float)-q,q,X,trn,test,ok,mode)
        pred[name]=Y
    target_cut=float(np.median(amp[trn&ao]))
    token=2*y.astype(int)+(amp>target_cut).astype(int)
    pdtoken={m:token_probs(t,h,token,ao,trn,test,m) for m in MODES}
    def summarize(mask):
        yy=y[mask];months=t[mask].astype('datetime64[s]').astype('datetime64[M]')
        masks=np.asarray([months==x for x in np.unique(months)])
        count=np.c_[(masks&yy).sum(1),(masks&~yy).sum(1)]
        J=np.random.default_rng(20261215).integers(len(count),size=(2000,len(count)));den=count[J].sum(1)
        def ba(a):return float((a[yy].mean()+a[~yy].mean())*.5)
        U={}
        for name,Y in pred.items():
            f=(Y['frozen'][0][mask]>p[mask])==yy
            U[name]={}
            for m,(v,_unused) in Y.items():
                h1=(v[mask]>p[mask])==yy
                delta=h1.astype(int)-f.astype(int)
                D=np.c_[((masks&yy)*delta).sum(1),((masks&~yy)*delta).sum(1)]
                A=np.c_[(masks&yy&h1).sum(1),(masks&~yy&h1).sum(1)]
                boot=(D[J].sum(1)/den).mean(1)
                U[name][m]=dict(ba=ba(h1),brier=float(np.square(v[mask]-yy).mean()),
                                  repairs=int(sum(delta>0)),harms=int(sum(delta<0)),
                                  delta_ci_points=np.quantile(100*boot,[.025,.975]).tolist(),
                                  delta_lower_points=float(np.quantile(100*boot,.05)),
                                  abs_lower=float(np.quantile((A[J].sum(1)/den).mean(1),.05)))
        base=(q[mask]>p[mask])==yy
        mt=mask&ao
        mtm=t[mt].astype('datetime64[s]').astype('datetime64[M]')
        Ms=np.asarray([mtm==x for x in np.unique(mtm)])
        Js=np.random.default_rng(20261215).integers(len(Ms),size=(2000,len(Ms)));dn=Ms.sum(1)[Js].sum(1)
        baseline_arg=pdtoken["frozen"][0][mt].argmax(1)==token[mt]
        token_results={}
        for m,(D,_) in pdtoken.items():
            pr=D[mt]; yy0=token[mt]; good=pr.argmax(1)==yy0; delta=good.astype(int)-baseline_arg
            token_results[m]=dict(top1=float(good.mean()),logloss=float(-np.log(pr[np.arange(len(pr)),yy0]).mean()),
               delta_ci_points=np.quantile(100*(Ms@delta)[Js].sum(1)/dn,[.025,.975]).tolist())
        return dict(n=int(mask.sum()),n_token=int(mt.sum()),baseline=ba(base),strategies=U,tokens=token_results)
    result={'union':summarize(test)}
    for year in (2020,2021):
        m=test&(t.astype('datetime64[s]').astype('datetime64[Y]')==np.datetime64(str(year),'Y'))
        result[str(year)]=summarize(m)
    expected={'H1':{'recurrence':.551584470216747,'chord':.551587038705734,'motion':.55032299009771876},
              'D1':{'trunk':.6009478672985782,'intervals':.6009478672985782,'signed_volume':.6005503745604648}}
    check_year='union' if which=='H1' else '2020'
    for k,v in expected[which].items():assert abs(result[check_year]['strategies'][k]['frozen']['ba']-v)<1e-10
    return dict(test=result, train=int(sum(trn)), valid_strategy=int(sum(test&ok)), valid_token=int(sum(test&ao)),
       amplitude_median_train=target_cut,direction_updates={k:{m:int(n) for m,(_,n) in Y.items()} for k,Y in pred.items()},
       token_updates={m:int(n) for m,(_,n) in pdtoken.items()})

def main():
    prequential_selftest()
    c,a=read('H1',Path('input'),H);keep=c<END;c,a=c[keep],a[keep]
    assert sha256(c.astype('<i8').tobytes()+a.astype('<f8').tobytes()).hexdigest()==PIN
    R={k:evaluate(k,c,a) for k in ('H1','D1')}
    print(json.dumps(dict(H1_data_pin=PIN,baseline_pin=PINS,results=R),indent=2))
if __name__=='__main__':main()

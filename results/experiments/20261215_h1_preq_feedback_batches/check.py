from pathlib import Path
from hashlib import sha1,sha256
import sys,json
import numpy as np

def load(f,blob):
    s=Path(f).read_bytes()
    assert sha1(f'blob {len(s)}\0'.encode()+s).hexdigest()==blob
    return s.decode()
def stamp(y):
    return int(np.datetime64(str(y),'s').astype('int64'))

def replay(t,h,X,y,W,test,valid,predict,period,reverse):
    sel=np.flatnonzero(test)
    known=((t[sel]+period-1)//period)*period
    assert np.all(known>=t[sel]) and np.all(np.diff(known)>=0)
    out=np.full((len(t),4),.25); M=W.copy(); p=0; n=0
    for j in sel:
        cut=t[j]-h
        while p<len(sel) and known[p]<=cut:
            end=int(np.searchsorted(known,known[p],side='right'))
            ids=sel[p:end]
            for k in (ids[::-1] if reverse else ids):
                assert k<j and t[k]<=cut
                if not valid[k]:continue
                g=predict(X[k]@M)
                g[y[k]]-=1
                eta=.01/np.sqrt(1+n/256)
                M-=eta*(np.outer(X[k],g)+.01*M)
                n+=1
            p=end
        if valid[j]:out[j]=predict(X[j]@M)
    np.testing.assert_allclose(out.sum(1),1)
    return out,n

def selfcheck(g):
    t=np.arange(1,33); X=np.c_[np.ones(32),np.arange(32.)/32]; y=t%4
    W=g['initial'](X[:5],y[:5]); te=t>=6; ok=np.ones(len(t),bool); pre=g['probabilities']
    n0=g['online'](t,1,X,y,W,te,ok,'decaying')
    for reverse in [False,True]:
        p,n=replay(t,1,X,y,W,te,ok,pre,1,reverse)
        assert n==n0[1]
        np.testing.assert_array_equal(p,n0[0])
        b,n=replay(t,1,X,y,W,te,ok,pre,6,reverse)
        alt=y.copy();alt[17]=(alt[17]+1)%4
        d,n2=replay(t,1,X,alt,W,te,ok,pre,6,reverse)
        assert n==n2
        np.testing.assert_array_equal(b[t<=18],d[t<=18])
        assert np.any(b[t>18]!=d[t>18])

def report(g,ns,c,a):
    t,h,y,q,p,test,ok,train,F,amp,ao=ns['load_all']('H1',c,a)
    assert np.all(t[test]<ns['END']) and np.max(t[train])<ns['START']-h
    lim=float(np.median(amp[train&ao])); to=2*y.astype(int)+(amp>lim).astype(int)
    prev,seen=ns['exact'](t,t-h)
    valid=seen&ao[prev]&ao&ok
    ctx=np.eye(4)[to[prev]]
    n=int(test.sum()); ix=np.arange(n); tok=to[test]; wh=y[test]
    block=t[test].astype('datetime64[s]').astype('datetime64[M]')
    B=np.asarray([block==m for m in np.unique(block)])
    J=np.random.default_rng(20261215).integers(len(B),size=(2000,len(B)))
    denom=B.sum(1)[J].sum(1)
    ci=lambda delta:np.quantile((B@delta)[J].sum(1)/denom,[.025,.975]).tolist()
    direction=lambda hit:float(50*(hit[wh].mean()+hit[~wh].mean()))
    scores={}
    for name in ('recurrence','motion'):
        raw=F[name]; ctrain=train&valid
        V=raw[ctrain]
        X=np.c_[np.ones(len(t)),np.clip((raw-V.mean(0))/np.maximum(V.std(0),1e-8),-4,4),ctx]
        W=g['initial'](X[ctrain],to[ctrain])
        runs={k:g['online'](t,h,X,to,W,test,valid,m) for k,m in [('frozen','frozen'),('nominal','decaying')]}
        for k,r in [('oldest_first',False),('newest_first',True)]:
            runs[k]=replay(t,h,X,to,W,test,valid,g['probabilities'],6*h,r)
        assert runs['oldest_first'][1]==runs['newest_first'][1]
        hits={}; ll={}; o={}
        for k,(A,updated) in runs.items():
            B0=A[test]
            hits[k]=(B0.argmax(1)==tok).astype(int)
            ll[k]=-np.log(B0[ix,tok])
            o[k]=dict(top1=float(hits[k].mean()),loss=float(ll[k].mean()),
                      direction=direction((B0[:,2:].sum(1)>.5)==wh),updates=updated)
        dif=100*(hits['newest_first']-hits['oldest_first'])
        dl=ll['oldest_first']-ll['newest_first']
        o['pair_newest_minus_oldest']=dict(top1_points=float(dif.mean()),top1_ci=ci(dif),
                                          logloss_gain=float(dl.mean()),logloss_ci=ci(dl))
        scores[name]=o
    return dict(n=n,cut_direction=direction((q[test]>p[test])==wh),grammars=scores)

def go():
    base=load(sys.argv[1],'10c6180e85ec6d893f128f902da9568d4825835b')
    exact=load(sys.argv[2],'db398c6201313831583e1eb98004c5a69d975803')

    ns0={'__name__':'__replay__'};exec(base,ns0)
    c,a=ns0['read']('H1',Path('input'),3600)
    assert np.all(c<=stamp(2022))
    k=c<stamp(2022);c,a=c[k],a[k]
    assert sha256(c.astype('<i8').tobytes()+a.astype('<f8').tobytes()).hexdigest()==ns0['PIN']
    out={};g={'__name__':'__replay__'};exec(exact,g);selfcheck(g)
    for start in (2018,2020):
        ns={'__name__':'__replay__'};exec(base,ns)
        ns.update(START=stamp(start),END=stamp(start+2))
        original=ns['load_all']
        def wrapped(which,c0,a0):
            t,h,y,q,p,test,ok,train,F,amp,ao=original(which,c0,a0)
            return t,h,y,q,p,test&ao,ok,train&(t>=stamp(start-1))&(t<stamp(start)-h),F,amp,ao
        ns['load_all']=wrapped
        k=c<ns['END']
        out[str(start)]=report(g,ns,c[k],a[k])
    print(json.dumps(out,indent=2))
if __name__=='__main__':go()

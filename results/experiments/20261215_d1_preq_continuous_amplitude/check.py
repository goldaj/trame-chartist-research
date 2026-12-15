from pathlib import Path
from hashlib import sha1,sha256
import sys,json
import numpy as np
def stamp(n):return int(np.datetime64(str(n),'s').astype('int64'))

def metrics(x,w,target):
    assert len(x)>0 and abs(sum(w)-1)<1e-10
    k=np.argsort(x,kind='stable');x=x[k];w=w[k]
    cw=np.cumsum(w); sw=np.cumsum(w*x)
    half=w@(x*(cw-w)-(sw-w*x))
    c=w@abs(x-target)-half
    med=x[min(np.searchsorted(cw,.5),len(x)-1)]
    assert c>=-1e-10
    return c,abs(med-target)

def run(B,c,a):
    t,h,y,q,p,test,ok,train,F,amp,valid=B['load_all']('D1',c,a)
    train=train&(t>=stamp(2017))&(t<B['START']-h)
    test=test&valid
    prev,seen=B['exact'](t,t-h)
    admitted=valid&valid[prev]&seen&ok
    source=(train|test)&admitted
    hist=amp[train&admitted]*10000
    keys=('fixed','rolling','conditional')
    vals={k:[] for k in keys}; counts=[];fallback=0
    for j in np.flatnonzero(test):
        origin=t[j]-h
        look=np.flatnonzero(source&(t>origin-90*h)&(t<=origin))
        assert np.all(t[look]<=origin) and np.all(look<j)
        x=amp[look]*10000; signs=y[look]; target=amp[j]*10000
        assert np.isfinite(target) and len(x)>0
        counts.append(len(x))
        base=np.ones(len(x))/len(x)
        mix=base
        if signs.any() and (~signs).any():
            mix=np.where(signs,q[j]/signs.sum(),(1-q[j])/(~signs).sum())
        else:fallback+=1
        for key,z,w in [('fixed',hist,np.ones(len(hist))/len(hist)),('rolling',x,base),('conditional',x,mix)]:
            vals[key].append(metrics(z,w,target))
    vals={k:np.asarray(v) for k,v in vals.items()}
    T=t[test].astype('datetime64[s]').astype('datetime64[M]')
    M=np.array([T==j for j in np.unique(T)],int)
    J=np.random.default_rng(20261215).integers(len(M),size=(2000,len(M)))
    dn=M.sum(1)[J].sum(1)
    def pair(older,newer):
        dd=vals[older]-vals[newer]
        return {k:dict(gain=float(dd[:,i].mean()),CI=np.quantile((M@dd[:,i])[J].sum(1)/dn,[.025,.975]).tolist()) for i,k in enumerate(('CRPS','MAE'))}
    return dict(n=int(test.sum()),count_range=[min(counts),max(counts)],fallback=fallback,
                scores={k:dict(CRPS=float(v[:,0].mean()),MAE=float(v[:,1].mean())) for k,v in vals.items()},
                rolling_vs_fixed=pair('fixed','rolling'),conditional_vs_rolling=pair('rolling','conditional'))

def main():
    np.testing.assert_allclose(metrics(np.array([0.,2.]),np.array([.5,.5]),1),(.5,1.))
    b=Path(sys.argv[1]).read_bytes()
    assert sha1(f'blob {len(b)}\0'.encode()+b).hexdigest()=='10c6180e85ec6d893f128f902da9568d4825835b'
    d={'__name__':'__replay__'};exec(b,d)
    c,a=d['read']('H1',Path('input'),3600);assert np.all(c<=stamp(2022))
    k=c<stamp(2022);c,a=c[k],a[k]
    assert sha256(c.astype('<i8').tobytes()+a.astype('<f8').tobytes()).hexdigest()==d['PIN']
    out={}
    for s in (2018,2020):
        ns={'__name__':'__replay__'};exec(b,ns);ns.update(START=stamp(s),END=stamp(s+2))
        k=c<ns['END'];out[str(s)]=run(ns,c[k],a[k])
    print(json.dumps(out,indent=2))
if __name__=='__main__':main()

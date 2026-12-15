from pathlib import Path
from hashlib import sha1,sha256
import sys,json
import numpy as np
def stamp(y):
    return int(np.datetime64(str(y),'s').astype('int64'))
def tokens(u,v,w):
    A=(w>=u.min(1)[:,None])&(w<=u.max(1)[:,None])
    B=(w>=v.min(1)[:,None])&(w<=v.max(1)[:,None])
    return A.astype(int)+2*B.astype(int)
def traits(z):
    signed=(z==2).astype(int)-(z==1).astype(int)
    return np.c_[signed.mean(1),(z==3).mean(1),(signed[:,1:]*signed[:,:-1]<0).mean(1),signed[:,-8:].mean(1)]
def fixture():
    x=np.array([[0,2],[0,2]])
    a=np.array([[3,4],[1,3]])
    b=np.array([[1,2.5,3],[1,2.5,3]])
    np.testing.assert_array_equal(tokens(x,a,b),[[1,0,2],[3,2,2]])
def planes(ns,c,a,t,h):
    grid=t[:,None]-h-3600*np.arange(72,0,-1)
    j,seen=ns['exact'](c,grid)
    v=seen.all(1)&np.isfinite(a[j][:,:,[3,4]]).all((1,2))&(a[j,3]>0).all(1)&(a[j,4]>=0).all(1)
    assert np.all(c[j[v]]==grid[v]) and np.all(grid[v,-1]==t[v]-h-3600)
    bars=a[j].copy();bars[~v]=1
    V=np.log(bars[:,:,3]).reshape(-1,3,24)
    U=V[:,0]; W=V[:,1]; Z=V[:,2]
    base=np.c_[Z[:,-1]-Z[:,0],np.abs(np.diff(Z,axis=1)).sum(1),np.ptp(W,axis=1)-np.ptp(U,axis=1),np.log1p(bars[:,-24:,4].sum(1))]
    actual=tokens(U,W,Z)
    return base,actual,v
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
def run(ns,c,a,start):
    t,h,y,q,p,test,ok,train,F,amp,ao=ns['load_all']('D1',c,a)
    hist,z,v=planes(ns,c,a,t,h)
    idx=len(c)//2;future=a.copy();future[idx:,3]*=7
    known=t-h<=c[idx]
    np.testing.assert_array_equal(planes(ns,c,future,t[known],h)[1],z[known])
    v&=ok&ao
    train=train&(t>=stamp(start-1))&(t<stamp(start)-h)&v
    eligible=test&ao
    test=eligible
    X=traits(z);Y=traits(np.roll(z,12,axis=1))
    np.testing.assert_array_equal(X[:,:2],Y[:,:2])
    yy=y[test]; res={}; hit={}
    pb=t[test].astype('datetime64[s]').astype('datetime64[M]')
    B=np.asarray([pb==m for m in np.unique(pb)],dtype=int)
    J=np.random.default_rng(20261215).integers(len(B),size=(2000,len(B)))
    def score(names, probs, votes):
        hits=(votes==yy)
        hit[names]=hits
        res[names]=dict(BA=float(50*(hits[yy].mean()+hits[~yy].mean())),Brier=float(np.mean((probs-yy)**2)))
    score('TWIN',q[test],q[test]>p[test])
    for name in ('trunk','forward','rotated'):
        z=hist if name=='trunk' else np.c_[hist,(X if name=='forward' else Y)]
        pr=fit(z,y,train,test)
        score(name,np.where(v[test],pr,q[test]),np.where(v[test],pr>.5,q[test]>p[test]))
    for k in ('TWIN','trunk','rotated'):
        d=hit['forward'].astype(int)-hit[k]
        dd=50*((B@(d*yy))[J].sum(1)/(B@yy)[J].sum(1)+(B@(d*~yy))[J].sum(1)/(B@~yy)[J].sum(1))
        res['forward_vs_'+k]=dict(BA_points=res['forward']['BA']-res[k]['BA'],CI=np.quantile(dd,[.025,.975]).tolist())
    return dict(n_possible=int(sum(eligible)),n=int(sum(test)),n_with_context=int(sum(test&v)),train=int(sum(train)),result=res)
def main():
    fixture()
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

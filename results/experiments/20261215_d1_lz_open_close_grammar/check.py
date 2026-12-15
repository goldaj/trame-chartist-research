from pathlib import Path
from hashlib import sha1,sha256
import sys,json
import numpy as np
def stamp(y):
    return int(np.datetime64(str(y),'s').astype('int64'))
def parse(x):
    book=set(); w=(); phrases=[]
    for a in map(int,x):
        w=w+(a,)
        if w not in book:
            book.add(w); phrases.append(w);w=()
    return phrases,w
def traits(x):
    p,w=parse(x)
    assert sum(map(len,p))+len(w)==len(x)
    return [len(p),max(map(len,p)),len(w),sum(p[-1])/len(p[-1])]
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
    grid=t[:,None]-h-3600*np.arange(23,-1,-1)
    j,seen=ns['exact'](c,grid)
    v=seen.all(1)&ok&ao
    assert (c[j[v]]==grid[v]).all() and (grid[v,-1]==t[v]-h).all()
    train=train&(t>=stamp(start-1))&(t<stamp(start)-h)&v
    eligible=test&ao
    test=test&v
    seq=np.log(a[j,3]/a[j,0]); neutral=.5*np.median(abs(seq),axis=1)
    s=np.sign(seq)*((abs(seq)>neutral[:,None])).astype(int)
    hist=np.stack([(s==i).mean(1) for i in (-1,0,1)],axis=1)
    np.testing.assert_array_equal(hist,np.stack([(s[:,::-1]==i).mean(1) for i in (-1,0,1)],axis=1))
    yy=y[test]; res={}; hit={}
    pb=t[test].astype('datetime64[s]').astype('datetime64[M]')
    B=np.asarray([pb==m for m in np.unique(pb)],dtype=int)
    J=np.random.default_rng(20261215).integers(len(B),size=(2000,len(B)))
    def score(names, probs, votes):
        hits=(votes==yy)
        hit[names]=hits
        res[names]=dict(BA=float(50*(hits[yy].mean()+hits[~yy].mean())),Brier=float(np.mean((probs-yy)**2)))
    score('TWIN',q[test],q[test]>p[test])
    for name in ('hist','forward','reversed'):
        z=hist if name=='hist' else np.c_[hist,np.array([traits(x) for x in (s if name=='forward' else s[:,::-1])])]
        pr=fit(z,y,train,test)
        score(name,pr,pr>.5)
    for k in ('TWIN','hist','reversed'):
        d=hit['forward'].astype(int)-hit[k]
        dd=50*((B@(d*yy))[J].sum(1)/(B@yy)[J].sum(1)+(B@(d*~yy))[J].sum(1)/(B@~yy)[J].sum(1))
        res['forward_vs_'+k]=dict(BA_points=res['forward']['BA']-res[k]['BA'],CI=np.quantile(dd,[.025,.975]).tolist())
    return dict(n_possible=int(sum(eligible)),n=int(sum(test)),train=int(sum(train)),result=res)
def main():
    p,w=parse([1,1,1,1]);assert p==[(1,),(1,1)] and w==(1,)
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

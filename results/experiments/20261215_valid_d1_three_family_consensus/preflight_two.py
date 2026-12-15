from pathlib import Path
import contextlib,io,sys,hashlib,json
import numpy as np
W=[(Path(s),k) for s,k in zip(sys.argv[1:4],('large','same','market'))]
tpl,archive=map(Path,sys.argv[4:6])
pins=["b5322d23724fcac9a2133b78f6a9886d5d1c799104fe87a4a07eee8d285e9670","6bd447a3ae00630f737dc8eb5a80959ac1ac5886bda02deb3871d71ad5866cff","50252e8acc2e4233b3fcdf7870e7ad4ee2c75d8b6fa50c67260c2accd7739459","1233dfcca13d6bb5d095af7e965a5d9b1898b3e5810532196b5ddae719ec1520","8e895553dae7a2c7d0951abbffb50f921b98eeedf1e6766391cba91704d2db3f"]
check=[p for p,k in W]+[tpl,archive]
assert [hashlib.sha256(p.read_bytes()).hexdigest() for p in (check[:2]+check[3:4])]==pins[:2]+pins[3:4]
R={}
for h,(p,k) in enumerate(W[:2]):
    C={}
    def collect(yr,t,y,p,q,P,m,train):
        C[yr]=(t[m].copy(),y[m].copy(),p[m].copy(),q[m].copy(),P[k][m].copy())
    raw=p.read_text()
    n="exec(compile(s,str(src),'exec'))"
    assert raw.count(n)==1
    instrument="s=s.replace('        scr={}', '        _collector(yr,t,y,p,q,P,m,train)\\n        scr={}');"
    raw=raw.replace(n,instrument+n)
    old=sys.argv
    sys.argv=[str(p),str(tpl)]+([str(archive)] if h==2 else [])
    try:
        with contextlib.redirect_stdout(io.StringIO()):
            exec(compile(raw,str(p),'exec'),{'_collector':collect,'__name__':'__main__'})
    finally:sys.argv=old
    assert set(C)=={2020,2021};R[k]=C
D={}
for yr in (2020,2021):
    x=R['large'][yr];t,y,p,q,_=x
    for v in R.values():
        for a,b in zip(x[:4],v[yr][:4]):np.testing.assert_equal(a,b)
    Q=np.array([v[yr][-1] for v in R.values()]);B=q>p;H=B==y
    votes=(Q>p)!=B[None,:];n=votes.sum(0)
    P0={'TWIN':q,'mean':Q.mean(0)}
    for j in (2,):
        A=n>=j;v=q.copy();v[A]=(Q[:,A]*votes[:,A]).sum(0)/n[A]
        assert np.all((v[A]>p[A])!=B[A])
        P0['quorum'+str(j)]=v
    _,g=np.unique(t.astype('datetime64[s]').astype('datetime64[M]'),return_inverse=True)
    N=np.c_[np.bincount(g,weights=y),np.bincount(g,weights=~y)]
    J=np.random.default_rng(20261215).integers(len(N),size=(1200,len(N)));tot=N[J].sum(1)
    def ba(h):return float((h[y].mean()+h[~y].mean())/2)
    def score(v):
        h=(v>p)==y;z=h.astype(int)-H.astype(int)
        W=np.c_[np.bincount(g,weights=z*y),np.bincount(g,weights=z*~y)]
        return dict(ba=ba(h),brier=float(np.square(v-y).mean()),repair=int(sum(h&~H)),harm=int(sum(~h&H)),
            ci_cut=np.quantile(100*(W[J].sum(1)/tot).mean(1),[.025,.975]).tolist())
    good=(Q>p)==y
    O=H|good.any(0)
    only={k:int(sum(good[j]&~H&~np.delete(good,j,axis=0).any(0))) for j,k in enumerate(R)}
    D[yr]=dict(n=len(y),scores={k:score(v) for k,v in P0.items()},oracle=ba(O),unique=only,
      quorum={j:dict(n=int(sum(n==j)),repairs=int(sum((n==j)&~H)),harms=int(sum((n==j)&H))) for j in (1,2,3)})
print(json.dumps(dict(pins=pins,data=D),indent=2))


from pathlib import Path
from hashlib import sha256
import sys
pins=['fa85fdf96b2570cca7f8bcba765fb4d4dd661c25e794a05d72b68cce3dd6b609',
      '6158fe061129ad2054d7eedc92fa219d77f36dc8664ea1baca4c8ea9a0518d8b',
      '8ff49e9b56d418dd7512d191a9d48a3f8419c5b28aef458be0b8863f95b7d002']
for loc,pin in zip(sys.argv[3:6],pins):
    assert sha256(Path(loc).read_bytes()).hexdigest()==pin
parent_source=Path(sys.argv[5]).read_text()
exec(compile(parent_source.split('\ndef label(',1)[0],sys.argv[5],'exec'))
from scipy.optimize import minimize
from math import gcd
N=24
REF={}
for k in range(N+1):
    q=np.diff((np.arange(N+1)*k)//N)
    assert q.sum()==k
    period=N//gcd(N,k)
    r=np.array([np.roll(q,i) for i in range(period)])
    assert len(set(map(tuple,r)))==period
    REF[k]=(r,np.exp(2j*np.pi*np.arange(period)/period),q)
def rhythm(w):
    k=int(sum(w)); a,z,_=REF[k]
    d=(a!=w).sum(1)
    mn=int(d.min())
    c=z[d==mn].mean() if len(a)>1 else 0j
    return (k/N,mn/N,c.real,c.imag,len(a))
def encode(book,org):
    tt=[org-H-k*H for k in range(23,-1,-1)]
    if not all(x in book for x in tt):return None
    assert tt[-1]==org-H
    r=np.asarray([np.log(book[i][1]/book[i][0]) for i in tt])
    x=(r>0).astype(int); f=r.reshape(4,6)
    return np.r_[f.sum(1),abs(f).sum(1),rhythm(x)],int(sum(r==0))
for k,(a,z,x) in REF.items():
    X=rhythm(x);R=rhythm(np.roll(x,6))
    assert X[:2]==R[:2] and X[1]==0
    np.testing.assert_allclose(complex(*R[2:4]),complex(*X[2:4])*np.exp(12j*np.pi/len(a)),atol=1e-12)
assert rhythm(np.r_[np.ones(8),np.zeros(16)])[1]>0
o0=1577836800
toy={i:s for i,s in B.items() if o0-24*H<=i<=o0-H}
toy[o0]=(1e-8,1e15,1e15,1e-8)
np.testing.assert_equal(encode(B,o0)[0],encode(toy,o0)[0])
assert sha256(pred.read_bytes()).hexdigest()=="2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383"
j=np.load(pred);t=j['t'];o=t-D;y=j['y'].astype(bool);p=j['prior'];base=j['additive']
assert len(t)==1826 and t.max()<END and np.all(o%D==0)
U=[encode(B,k) for k in o];ok=np.array([v is not None for v in U])
tr=ok&(t<o0)
assert sum(tr)>900
F=np.array([v[0] if v is not None else np.zeros(13) for v in U])
def fit(n):
    sc=StandardScaler().fit(F[tr,:n]);X=np.c_[np.ones(len(F)),sc.transform(F[:,:n])]
    Y=y[tr];Z=X[tr];w=np.where(Y,.5/sum(Y),.5/sum(~Y))
    def f(q):
        z=Z@q; c=q.copy();c[0]=0
        return float(w@(np.logaddexp(0,z)-Y*z)+.03*(c@c)),Z.T@(w*(expit(z)-Y))+.06*c
    m=minimize(f,np.zeros(n+1),method='BFGS',jac=True,tol=1e-10)
    assert m.success or np.linalg.norm(m.jac)<1e-7
    return sc,m.x[1:]
def apply(n,S,a,F):
    q=base.copy()
    q[ok]=expit(logit(base[ok])+.25*(S.transform(F[ok,:n])@a))
    return q
R={'TWIN':base}
for n,nm in [(9,'counts'),(10,'distance'),(12,'phase')]:
    sc,w=fit(n)
    R[nm]=apply(n,sc,w,F)
    if n==12:
        W=F.copy()
        z=(W[ok,10]+1j*W[ok,11])*np.exp(12j*np.pi/W[ok,12])
        W[ok,10]=z.real;W[ok,11]=z.imag
        R['phase_rotated']=apply(n,sc,w,W)
res=dict(train=int(sum(tr)),years={})
for yr in (2020,2021):
    m=o.astype('datetime64[s]').astype('datetime64[Y]').astype(int)+1970==yr
    Y=y[m];B0=base[m];P0=p[m];h=(B0>P0)==Y;w=np.where(Y,.5/sum(Y),.5/sum(~Y))
    _,g=np.unique(o[m].astype('datetime64[s]').astype('datetime64[M]'),return_inverse=True)
    b=np.random.default_rng(20261215).integers(g.max()+1,size=(4096,g.max()+1))
    den=np.stack([np.bincount(g,weights=Y),np.bincount(g,weights=~Y)],axis=1)[b].sum(1)
    out={}
    for nm,A in R.items():
        q=A[m];hit=(q>P0)==Y;d=hit.astype(int)-h.astype(int)
        num=np.stack([np.bincount(g,weights=d*Y),np.bincount(g,weights=d*~Y)],axis=1)[b].sum(1)
        out[nm]=dict(ba=float(w@hit),brier=float(np.square(q-Y).mean()),repair=int(sum(d==1)),
                    harm=int(sum(d==-1)),pp95=(100*np.quantile((num/den).mean(1),[.025,.975])).tolist())
    res['years'][yr]=dict(n=int(sum(m)),qualified=int(sum(m&ok)),zeros_in_words=sum(U[k][1] for k in np.flatnonzero(m&ok)),
                  nontrivial_phase=int(sum(m&ok&(np.linalg.norm(F[:,10:12],axis=1)>1e-12))),scores=out)
print(json.dumps(res,indent=2))

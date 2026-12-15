from pathlib import Path
from hashlib import sha256
import sys
p0=Path(sys.argv[3])
assert sha256(p0.read_bytes()).hexdigest()=="72d40d5b555e6190be371ab63d31d344b9c07c64c0661ed3d3f643aadc4f097f"
exec(compile(p0.read_text().split('\ndef encode(',1)[0],str(p0),'exec'))
from scipy.optimize import minimize
from sklearn.preprocessing import StandardScaler
PINS.update({2017:'4c215e549bc5898ef52f299332baf65753384ffa19bd0163ec3b8a3eb3927c5e',
      2018:'5d545a64fe6358f7fad25c60086f91753318c8cff5c213f6dee929efc8eec822',
      2019:'0398e6c1e3989710b5354a32f1da76c6db47cc965e6c0d34a40578f799665e8c'})
def part(x,T,V):
    P=[]
    for j in range(1,len(x)-1):
        a=x[j]
        if a<=max(x[j-1],x[j+1]):continue
        L=j-1;R=j+1
        while L>0 and x[L]<=a:L-=1
        while R<len(x)-1 and x[R]<=a:R+=1
        b=max(min(x[L:j]),min(x[j+1:R+1]))
        P.append((a-b,T[j]))
    q=sum(p for p,_ in P)
    return (max((s for s,_ in P),default=0.)/V,q/V,
            sum(p*t for p,t in P)/q if q else 0.,float(np.mean(T[x==np.max(x)])))
def describe(x):
    V=abs(np.diff(x)).sum() or 1
    T=np.linspace(-1.,1.,len(x))
    a=part(x,T,V);b=part(-x,T,V)
    return np.array([a[0],a[1],b[0],b[1],a[2],b[2],a[3],b[3]])
fixture=np.array([0,5,0,1,-2,1,-2,3,1])
P=describe(fixture);R=describe(fixture[::-1])
np.testing.assert_allclose(P[:4],R[:4])
np.testing.assert_allclose(P[4:],-R[4:])
assert np.any(abs(P[4:6])>.1)
def enc(B,t0):
    tt=t0-M*np.arange(12,0,-1)
    assert tt[-1]==t0-M and tt[0]==t0-H
    if not all(k in B for k in tt):return None
    h=np.r_[0,np.cumsum([B[k] for k in tt])]
    return describe(h)
toy={m:float(m%3-1) for m in range(0,20*M,M)}
np.testing.assert_equal(enc(toy,15*M),enc({**toy,15*M:1e90,16*M:1e100},15*M))
book={}
for yr in range(2017,2022):book.update(bank(yr))
F=[enc(book,k) for k in o]
keep=np.array([f is not None for f in F]);X=np.array([f if f is not None else np.zeros(8) for f in F])
tr=keep&(t<1577836800)
assert sum(tr)>21000
Y=j['y'].astype(bool); p=j['prior'];base=j['cut']
def model(ids):
    G=X[:,ids]; sc=StandardScaler().fit(G[tr])
    S=np.c_[np.ones(len(X)),sc.transform(G)]
    T=S[tr];V=Y[tr];w=np.where(V,.5/sum(V),.5/sum(~V))
    def f(q):
        z=T@q; c=q.copy();c[0]=0
        return float(w@(np.logaddexp(0,z)-V*z)+.03*(c@c)), T.T@(w*(expit(z)-V))+.06*c
    m=minimize(f,np.zeros(S.shape[1]),method='BFGS',jac=True,tol=1e-10)
    assert m.success or np.linalg.norm(m.jac)<1e-7
    return sc,m.x[1:]
def blend(C,ids,G):
    sc,w=C;Z=base.copy()
    Z[keep]=expit(logit(base[keep])+.25*(sc.transform(G[keep][:,ids])@w))
    return Z
arms={}
for k,ids in [('relief',np.arange(4)),('order',np.arange(6)),('global_position',[0,1,2,3,6,7])]:
    c=model(ids);arms[k]=blend(c,ids,X)
    if k=='order':
        W=X.copy();W[:,4:6]*=-1
        arms['mirror']=blend(c,ids,W)
yrs=o.astype('datetime64[s]').astype('datetime64[Y]').astype(int)+1970
out=dict(train=int(sum(tr)),years={})
for yr in (2020,2021):
    m=yrs==yr;y=Y[m];obs=o[m];P=p[m];B0=base[m];h=(B0>P)==y
    w=np.where(y,.5/sum(y),.5/sum(~y))
    _,g=np.unique((obs+3*86400)//604800,return_inverse=True)
    b=np.random.default_rng(20261215).integers(g.max()+1,size=(4096,g.max()+1))
    den=np.stack([np.bincount(g,weights=y),np.bincount(g,weights=~y)],axis=1)[b].sum(1)
    R=dict(n=len(y),proper=int(sum(m&keep)),cut=float(w@h),cut_brier=float(np.square(B0-y).mean()))
    for nm,A in arms.items():
        q=A[m];hit=(q>P)==y; d=hit.astype(int)-h.astype(int)
        num=np.stack([np.bincount(g,weights=d*y),np.bincount(g,weights=d*~y)],axis=1)[b].sum(1)
        R[nm]=dict(ba=float(w@hit),brier=float(np.square(q-y).mean()),fix=int(sum(d==1)),
                    harm=int(sum(d==-1)),pp95=(100*np.quantile((num/den).mean(1),[.025,.975])).tolist())
    out['years'][yr]=R
print(json.dumps(out,indent=2))

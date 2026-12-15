import sys, hashlib
from pathlib import Path
src=Path(sys.argv[3]).read_bytes().rstrip(b'\n')+b'\n'
assert hashlib.sha256(src).hexdigest()=='257035df6b8eea748875acc080a40f73d6c3616ef68474e0bb58955f7f02cb5c'
exec(compile(src.decode().split('\ndef token(',1)[0],sys.argv[3],'exec'))
D=24*H
def parse(x,lifo):
    pending=[];side=0;emit=[]
    for t,b in enumerate(x,1):
        if not b:continue
        if not pending or side==b:
            pending.append(t);side=b
        else:
            i=pending.pop(-1 if lifo else 0);emit.append((t,t-i,b))
    return emit,pending
def stats(e,rot=False):
    if not e:return [0,0,0,0]
    t=np.array([v[1] for v in e]);z=np.array([v[2] for v in e])
    if rot:t=np.roll(t,1)
    return [t.sum(),t.max(),t[-1],t@z]
w=[-1,-1,1,1,0,1,-1,1,0]
assert stats(parse(w,True)[0])!=stats(parse(w,False)[0])
for i in range(len(w)):
    for q in (True,False):
        assert parse(w[:i],q)[0]==[e for e in parse(w,q)[0] if e[0]<=i]
assert parse([-1,1,1],True)[1]==[3]

def encode(rows):
    x=rows[:,0];r=x.reshape(4,6);a=np.where(x>=.0005,1,np.where(x<=-.0005,-1,0))
    L,p=parse(a,True);K,k=parse(a,False)
    assert [(a,c) for a,b0,c in L]==[(a,c) for a,b0,c in K] and len(p)==len(k)
    P=stats(L);Q=stats(K)
    return np.r_[r.sum(1),np.abs(r).sum(1),P,Q,stats(L,True),int(P!=Q)]
def token(t,b):
    keys=list(range(t-24*H,t,H))
    assert keys[-1]==t-H
    if not all(j in b for j in keys):return None
    return encode(np.array([b[j] for j in keys]))
z={k*H:(((-1)**k)*.002,10+2*k,2) for k in range(1,25)}
t0=25*H
np.testing.assert_equal(token(t0,z),token(t0,{**z,t0:(-100,1,1)}))
assert token(t0,{k:v for k,v in z.items() if k!=5*H}) is None

b,pins=read()
assert hashlib.sha256(pred.read_bytes()).hexdigest()=='2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383'
j=np.load(pred);t=j['t']; o=t-D; y=j['y'].astype(bool); p=j['prior'];base=j['additive']
assert len(t)==1826 and max(t)<END and np.all(o%D==0) and np.all(np.diff(o)>0)
years=o.astype('datetime64[s]').astype('datetime64[Y]').astype(int)+1970
F=[token(k,b) if z>=2019 else None for k,z in zip(o,years)]
ok=np.array([v is not None for v in F]);tr=ok&(years==2019)&(t<1577836800)
X=np.asarray([v if v is not None else np.zeros(21) for v in F]);arms={'TWIN':base}
for k,i in [('returns',[]),('lifo',range(8,12)),('fifo',range(12,16)),('matched',range(16,20))]:
    Z=X[:,[*range(8),*i]]
    sc=StandardScaler().fit(Z[tr]);m=LogisticRegression(C=.1,max_iter=500,tol=1e-10).fit(sc.transform(Z[tr]),y[tr])
    q=base.copy();a=m.predict_proba(sc.transform(Z[ok]))[:,1]
    q[ok]=expit(logit(np.clip(q[ok],1e-9,1-1e-9))+.25*(logit(np.clip(a,1e-9,1-1e-9))-logit(y[tr].mean())))
    arms[k]=q
out={'n_train':int(sum(tr)),'source_pins':pins,'years':{}}
for yr in (2020,2021):
    m=years==yr
    Y=y[m];th=p[m];hit0=(base[m]>th)==Y
    _,g=np.unique(o[m].astype('datetime64[s]').astype('datetime64[M]'),return_inverse=True)
    den=np.stack([np.bincount(g,weights=Y),np.bincount(g,weights=~Y)],axis=1)
    ix=np.random.default_rng(20261215).integers(len(den),size=(2000,len(den)));ds=den[ix].sum(1)
    ix,ds=ix[(ds>0).all(1)],ds[(ds>0).all(1)]
    R={}
    for k,W in arms.items():
        w=W[m];hit=(w>th)==Y;d=hit.astype(int)-hit0.astype(int)
        num=np.stack([np.bincount(g,weights=d*Y),np.bincount(g,weights=d*~Y)],axis=1)
        R[k]=dict(ba=float((hit[Y].mean()+hit[~Y].mean())/2),brier=float(np.mean((w-Y)**2)),fix=int(sum(d==1)),harm=int(sum(d==-1)),
                  pp95=(100*np.quantile((num[ix].sum(1)/ds).mean(1),[.025,.975])).tolist())
    out['years'][yr]=dict(n=int(sum(m)),qualified=int(sum(m&ok)),different_summary=int(sum(m&(X[:,20]>0))),scores=R)
print(json.dumps(out,indent=2))

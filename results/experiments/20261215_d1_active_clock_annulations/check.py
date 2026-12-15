import sys, hashlib
from pathlib import Path
src=Path(sys.argv[3]).read_bytes().rstrip(b'\n')+b'\n'
assert hashlib.sha256(src).hexdigest()=='257035df6b8eea748875acc080a40f73d6c3616ef68474e0bb58955f7f02cb5c'
exec(compile(src.decode().split('\ndef token(',1)[0],sys.argv[3],'exec'))
D=24*H
def parse(x,h,A):
    pending=[];side=0;emit=[];expired=0;clock=0
    for t,b in enumerate(x,1):
        clock+=bool(b)
        while pending and (t-pending[0][0]>h or clock-pending[0][1]>A):pending.pop(0);expired+=1
        if not b:continue
        if not pending or side==b:
            pending.append((t,clock));side=b
        else:
            i,j=pending.pop(0);emit.append((t,t-i,b,clock-j))
    assert np.count_nonzero(x)==2*len(emit)+len(pending)+expired
    return emit,pending
def stats(e,k,active=False):
    if not e:return [0,0,0,len(k)]
    t=np.array([v[3 if active else 1] for v in e]);z=np.array([v[2] for v in e])
    return [len(e),t@z,t[-1],len(k)]
w=[1,0,0,0,0,0,-1]
assert parse(w,99,3)[0]==[(7,6,-1,1)] and not parse(w,5,3)[0]
for i in range(len(w)):
    for h,k in [(3,99),(99,3),(5,3)]:
        assert parse(w[:i],h,k)[0]==[e for e in parse(w,h,k)[0] if e[0]<=i]

def encode(rows):
    x=rows[:,0];r=x.reshape(4,6);a=np.where(x>=.0005,1,np.where(x<=-.0005,-1,0))
    L,p=parse(a,99,3);K,k=parse(a,3,99);G,g=parse(a,5,3)
    return np.r_[r.sum(1),np.abs(r).sum(1),stats(L,p),stats(K,k),stats(G,g),stats(L,p,True),len(L),sum(e[1]>3 for e in L),int(G!=L)]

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
X=np.asarray([v if v is not None else np.zeros(27) for v in F]);arms={'TWIN':base}
for k,i in [('returns',[]),('activity',range(8,12)),('calendar',range(12,16)),('hybrid',range(16,20)),('activity_units',range(20,24))]:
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
    out['years'][yr]=dict(n=int(sum(m)),qualified=int(sum(m&ok)),activity_events=int(X[m,24].sum()),over3=int(X[m,25].sum()),hybrid_changed=int(X[m,26].sum()),scores=R)
print(json.dumps(out,indent=2))

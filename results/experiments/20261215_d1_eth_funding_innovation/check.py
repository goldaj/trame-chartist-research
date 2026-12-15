import sys, hashlib
from pathlib import Path
src=Path(sys.argv[3]).read_bytes().rstrip(b'\n')+b'\n'
assert hashlib.sha256(src).hexdigest()=='257035df6b8eea748875acc080a40f73d6c3616ef68474e0bb58955f7f02cb5c'
exec(compile(src.decode().split('\ndef token(',1)[0],sys.argv[3],'exec'))
D=24*H
from bisect import bisect_right
from zipfile import ZipFile
from io import BytesIO
def rates(f):
    v={};pins={}
    for y,m in [(y,m) for y in (2020,2021) for m in range(1,13)]:
        path=f/f'ETHUSDT-fundingRate-{y}-{m:02}.zip';b=path.read_bytes()
        k=Path(str(path)+'.CHECKSUM').read_text().split()[0].lower()
        assert hashlib.sha256(b).hexdigest()==k
        pins[path.name]=k
        with ZipFile(BytesIO(b)) as z:
            fn=[f for f in z.namelist() if f.endswith('.csv')];assert len(fn)==1
            for row in csv.reader(io.StringIO(z.read(fn[0]).decode())):
                if not row[0].isdigit():continue
                t=int(row[0]);assert t<1000*END and t not in v
                v[t]=(int(row[1]),float(row[2]))
    return v,pins
f,fp=rates(Path(sys.argv[4]));F=sorted(f)
def settle(t,F,f):
    i=bisect_right(F,1000*(t-H))-1
    if i<5 or t-F[i]/1000>9*H:return None
    a=F[i-5:i+1]
    if any(f[s][0]!=8 for s in a) or not all(7.5<=(r-l)/1000/H<=8.5 for l,r in zip(a,a[1:])):return None
    assert a[-1]<=1000*(t-H)
    x=np.array([f[s][1] for s in a])
    return np.r_[x[-2:],x[-2:]-np.median(x[:4]),x[2:4]-np.median(x[:2])]
def token(t,b):
    keys=list(range(t-24*H,t,H))
    assert keys[-1]==t-H
    g=settle(t,F,f)
    if g is None or not all(j in b for j in keys):return None
    r=np.array([b[j][0] for j in keys]).reshape(4,6)
    return np.r_[r.sum(1),np.abs(r).sum(1),g]
FF=[k*8*H*1000 for k in range(8)]
rr={k:(8,i*.125) for i,k in enumerate(FF)}
q=6*8*H+H
assert settle(q,FF,rr)[1]==.75 and settle(q-1,FF,rr)[1]==.625
np.testing.assert_equal(settle(q,FF,rr),settle(q,FF,{**rr,FF[-1]:(8,-9)}))

b,pins=read()
assert hashlib.sha256(pred.read_bytes()).hexdigest()=='2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383'
j=np.load(pred);t=j['t']; o=t-D; y=j['y'].astype(bool); p=j['prior'];base=j['additive']
assert len(t)==1826 and max(t)<END and np.all(o%D==0) and np.all(np.diff(o)>0)
years=o.astype('datetime64[s]').astype('datetime64[Y]').astype(int)+1970
F=[token(k,b) if z>=2019 else None for k,z in zip(o,years)]
ok=np.array([v is not None for v in F]);tr=ok&(years==2020)&(t<1609459200)
X=np.asarray([v if v is not None else np.zeros(14) for v in F]);arms={'TWIN':base}
for k,i in [('returns',[]),('levels',[8,9]),('innovation',[10,11]),('lag',[12,13])]:
    Z=X[:,[*range(8),*i]]
    sc=StandardScaler().fit(Z[tr]);m=LogisticRegression(C=.1,max_iter=500,tol=1e-10).fit(sc.transform(Z[tr]),y[tr])
    q=base.copy();a=m.predict_proba(sc.transform(Z[ok]))[:,1]
    q[ok]=expit(logit(np.clip(q[ok],1e-9,1-1e-9))+.25*(logit(np.clip(a,1e-9,1-1e-9))-logit(y[tr].mean())))
    arms[k]=q
out={'n_train':int(sum(tr)),'source_pins':pins|fp,'years':{}}
for yr,lo,hi in [('2021_S1',1609459200,1625097600),('2021_S2',1625097600,1640995200)]:
    m=(o>=lo)&(o<hi)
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
    out['years'][yr]=dict(n=int(sum(m)),qualified=int(sum(m&ok)),scores=R)
print(json.dumps(out,indent=2))

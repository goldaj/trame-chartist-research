import csv, io, zipfile, json, hashlib, sys
from pathlib import Path
import numpy as np
from scipy.special import expit,logit
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
H=3600; END=1640995200
root,pred=map(Path,sys.argv[1:3])
def read():
    book={}; pins={}
    for y in (2019,2020,2021):
        for m in range(1,13):
            f=root/f'BTCUSDT-1h-{y}-{m:02}.zip';b=f.read_bytes()
            h=Path(str(f)+'.CHECKSUM').read_text().split()[0].lower()
            assert hashlib.sha256(b).hexdigest()==h
            pins[f.name]=h
            with zipfile.ZipFile(io.BytesIO(b)) as z:
                files=[k for k in z.namelist() if k.endswith('.csv')];assert len(files)==1
                for q in csv.reader(io.StringIO(z.read(files[0]).decode())):
                    if q[0].lower() in ('open_time','opentime'):continue
                    a,c=int(q[0]),int(q[6])
                    if a%(H*1000) or c!=a+H*1000-1: continue
                    t=(c+1)//1000; assert t<=END and t not in book
                    o,cl,v,n=float(q[1]),float(q[4]),float(q[7]),int(q[8])
                    if min(o,cl,v,n)>0: book[t]=(np.log(cl/o),v,n)
    return book,pins
from bisect import bisect_right
from zipfile import ZipFile
from io import BytesIO
def rates(f,asset):
    v={};pins={}
    for y,m in [(y,m) for y in (2020,2021) for m in range(1,13)]:
        path=f/f'{asset}USDT-fundingRate-{y}-{m:02}.zip';b=path.read_bytes()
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
e0,fp=rates(Path(sys.argv[3]),"ETH");b0,bp=rates(Path(sys.argv[4]),"BTC");F=sorted(e0.keys()&b0.keys());f={k:(e0[k][0],e0[k][1]-b0[k][1]) for k in F if b0[k][0]==8};F=sorted(f);fp|=bp
def settle(t,F,f):
    i=bisect_right(F,1000*(t-H))-1
    if i<5 or t-F[i]/1000>9*H:return None
    a=F[i-5:i+1]
    if any(f[s][0]!=8 for s in a) or not all(7.5<=(r-l)/1000/H<=8.5 for l,r in zip(a,a[1:])):return None
    assert a[-1]<=1000*(t-H)
    x=np.array([f[s][1] for s in a])
    return np.r_[x[-2:],x[2:4],i]
def token(t,b):
    keys=list(range(t-15*H,t,H))
    assert keys[-1]==t-H
    g=settle(t,F,f)
    if g is None or not all(j in b for j in keys):return None
    age=(t-F[bisect_right(F,1000*(t-H))-1]/1000)/H
    c=np.array([b[k][0] for k in keys])
    i=int(g[-1]); own=[b0[F[j]][1] for j in (i-1,i)]
    return np.r_[c[-3:],np.mean(c[:12]),age,own,g[:4],F[i]/1000]
FF=[k*8*H*1000 for k in range(8)]
rr={k:(8,i*.125) for i,k in enumerate(FF)}
q=6*8*H+H
assert settle(q,FF,rr)[1]==.75 and settle(q-1,FF,rr)[1]==.625
np.testing.assert_equal(settle(q,FF,rr),settle(q,FF,{**rr,FF[-1]:(8,-9)}))

assert settle(q,FF[:4]+FF[5:],rr) is None

b,pins=read()
assert hashlib.sha256(pred.read_bytes()).hexdigest()=='ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546'
j=np.load(pred);t=j['t']; o=t-H; y=j['y'].astype(bool); p=j['prior'];base=j['cut']
assert len(t)==43800 and max(t)<END and np.all(o%H==0) and np.all(np.diff(o)>0)
years=o.astype('datetime64[s]').astype('datetime64[Y]').astype(int)+1970
F=[token(k,b) if z>=2019 else None for k,z in zip(o,years)]
ok=np.array([v is not None for v in F]);tr=ok&(years==2020)&(t<1609459200)
X=np.asarray([v if v is not None else np.zeros(12) for v in F]);arms={'CUT':base}
for k,i in [('returns',[]),('age',[4]),('btc_funding',[4,5,6]),('relative',[4,7,8]),('lag',[4,9,10])]:
    Z=X[:,[*range(4),*i]]
    sc=StandardScaler().fit(Z[tr]);m=LogisticRegression(C=.1,max_iter=500,tol=1e-10).fit(sc.transform(Z[tr]),y[tr])
    q=base.copy();a=m.predict_proba(sc.transform(Z[ok]))[:,1]
    q[ok]=expit(logit(np.clip(q[ok],1e-9,1-1e-9))+.25*(logit(np.clip(a,1e-9,1-1e-9))-logit(y[tr].mean())))
    arms[k]=q
out={'n_train':int(sum(tr)),'source_pins':pins|fp,'years':{}}
for yr,lo,hi in [('2021_S1',1609459200,1625097600),('2021_S2',1625097600,1640995200)]:
    m=(o>=lo)&(o<hi)
    Y=y[m];th=p[m];hit0=(base[m]>th)==Y
    _,g=np.unique((o[m]+3*24*H)//(7*24*H),return_inverse=True)
    den=np.stack([np.bincount(g,weights=Y),np.bincount(g,weights=~Y)],axis=1)
    ix=np.random.default_rng(20261215).integers(len(den),size=(2000,len(den)));ds=den[ix].sum(1)
    ix,ds=ix[(ds>0).all(1)],ds[(ds>0).all(1)]
    R={}
    for k,W in arms.items():
        w=W[m];hit=(w>th)==Y;d=hit.astype(int)-hit0.astype(int)
        num=np.stack([np.bincount(g,weights=d*Y),np.bincount(g,weights=d*~Y)],axis=1)
        R[k]=dict(ba=float((hit[Y].mean()+hit[~Y].mean())/2),brier=float(np.mean((w-Y)**2)),fix=int(sum(d==1)),harm=int(sum(d==-1)),
                  pp95=(100*np.quantile((num[ix].sum(1)/ds).mean(1),[.025,.975])).tolist())
    out['years'][yr]=dict(n=int(sum(m)),qualified=int(sum(m&ok)),distinct_events=int(len(np.unique(X[m&ok,11]))),scores=R)
print(json.dumps(out,indent=2))

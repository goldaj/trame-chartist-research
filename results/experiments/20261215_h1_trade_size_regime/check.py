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
def token(t,b):
    keys=[t-i*H for i in range(39,0,-1)]
    assert max(keys)==t-H
    if not all(j in b for j in keys):return None
    x=np.array([b[j] for j in keys])
    a=x[-3:]; old=x[-15:-3]; late=x[:15]; s=np.sign(np.median(a[:,0]))
    def rel(a,b,use_n):
        d=lambda q:q[:,1].mean()/q[:,2].mean() if use_n else q[:,1].mean()
        return np.log(d(a)/d(b))
    m=[rel(a,old,True),rel(a,old,False),rel(late[-3:],late[:12],True)]
    return np.r_[a[:,0],old[:,0].mean(),np.ravel([[v,v*s] for v in m])]
z={j*H:(.003,100.,10) for j in range(1,40)}
t0=40*H
q=token(t0,z)
np.testing.assert_equal(q,token(t0,{**z,t0:(-100,1,1)}))
assert token(t0,{k:v for k,v in z.items() if k!=39*H}) is None
q2=token(t0,{**z,39*H:(.003,100.,20)})
assert q[4]!=q2[4]
np.testing.assert_equal(q[:4],q2[:4]);np.testing.assert_equal(q[6:],q2[6:])
b,pins=read()
assert hashlib.sha256(pred.read_bytes()).hexdigest()=='ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546'
j=np.load(pred);t=j['t']; o=t-H; y=j['y'].astype(bool); p=j['prior'];base=j['cut']
assert len(t)==43800 and max(t)<END and np.all(o%H==0) and np.all(np.diff(o)>0)
years=o.astype('datetime64[s]').astype('datetime64[Y]').astype(int)+1970
F=[token(k,b) if z>=2019 else None for k,z in zip(o,years)]
ok=np.array([v is not None for v in F]);tr=ok&(years==2019)&(t<1577836800)
X=np.asarray([v if v is not None else np.zeros(10) for v in F]);arms={'CUT':base}
for k,i in [('returns',[]),('size',[4,5]),('volume',[6,7]),('lag24',[8,9])]:
    Z=X[:,[*range(4),*i]]
    sc=StandardScaler().fit(Z[tr]);m=LogisticRegression(C=.1,max_iter=500,tol=1e-10).fit(sc.transform(Z[tr]),y[tr])
    q=base.copy();a=m.predict_proba(sc.transform(Z[ok]))[:,1]
    q[ok]=expit(logit(np.clip(q[ok],1e-9,1-1e-9))+.25*(logit(np.clip(a,1e-9,1-1e-9))-logit(y[tr].mean())))
    arms[k]=q
out={'n_train':int(sum(tr)),'source_pins':pins,'years':{}}
for yr in (2020,2021):
    m=years==yr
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
    out['years'][yr]=dict(n=int(sum(m)),qualified=int(sum(m&ok)),scores=R)
print(json.dumps(out,indent=2))
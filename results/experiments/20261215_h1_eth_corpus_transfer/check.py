from pathlib import Path
from hashlib import sha256
import sys,csv,io,zipfile,json
import numpy as np,pandas as pd
from scipy.special import expit,logit
H=3600;END=1640995200
PINS={2020:'cf00dea50649de3d314e5884b86a36a9744ad8272f0825db0aa7f13389b5c532',
2021:'3e0a3d9f13ac913e0de20cc0d67e2104c434bb202e045a2638a59395928a2e70'}
root=Path(sys.argv[1]); pred=Path(sys.argv[2])
def load_bs(y):
    f=root/'input'/f'BTCUSD_bitstamp_1min_{y}.csv.gz'
    assert sha256(f.read_bytes()).hexdigest()==PINS[y]
    x=pd.read_csv(f,usecols=['datetime_utc','open','close'])
    t=pd.to_datetime(x.datetime_utc,utc=True).to_numpy(dtype='datetime64[s]').astype('int64')
    assert np.all(t%60==0) and np.all(np.diff(t)>0) and max(t)<END
    p=x[['open','close']].to_numpy()
    cuts=np.r_[0,np.flatnonzero(np.diff(t//H))+1,len(t)]
    out={}
    for l,r in zip(cuts,cuts[1:]):
        if r-l==60 and t[l]%H==0 and t[r-1]-t[l]==3540:
            out[int(t[l])+H]=(p[l,0],p[r-1,1])
    return out

from scipy.optimize import minimize
B=load_bs(2020)|load_bs(2021)
E={};pins={};rejected=0
for mo in range(1,13):
    p0=Path(sys.argv[3])/f'ETHUSDT-1h-2020-{mo:02}.zip'
    raw=p0.read_bytes(); pin,name=Path(str(p0)+'.CHECKSUM').read_text().split()
    assert name.lstrip('*')==p0.name and sha256(raw).hexdigest()==pin
    pins[str(mo)]=pin
    ym=np.datetime64(f'2020-{mo:02}','M')
    A=int(ym.astype('datetime64[s]').astype(int))
    Z=int((ym+1).astype('datetime64[s]').astype(int))
    with zipfile.ZipFile(io.BytesIO(raw)) as z:
        assert z.namelist()==[p0.stem+".csv"]
        for r in csv.reader(io.StringIO(z.read(z.namelist()[0]).decode())):
            if r[0].lower() in ('opentime','open_time'):continue
            u,v=int(r[0]),int(r[6])
            if not A*1000<=u<Z*1000 or u%(H*1000) or v!=u+H*1000-1:
                rejected+=1;continue
            k=(v+1)//1000
            if k>=1609459200:continue
            assert k not in E
            e,f=float(r[1]),float(r[4])
            assert np.isfinite(e) and np.isfinite(f) and e>0 and f>0
            E[k]=(e,f)
def token(r):
    s=abs(r).sum()
    if s==0:return np.zeros(5)
    times=np.linspace(-1,1,len(r))
    return np.array([sum(r[:3])/s,sum(r[3:])/s,
                     (abs(r[3:]).sum()-abs(r[:3]).sum())/s,np.mean(r>0),
                     np.mean(times[abs(r)==max(abs(r))])])
def feat(book,o):
    tt=[o-k*H for k in range(6,0,-1)]
    assert tt[-1]==o-H
    if not all(q in book for q in tt):return None
    r=np.array([np.log(book[q][1]/book[q][0]) for q in tt])
    return token(r)
f0=np.array([1.,1,-2,0,3,-2])
np.testing.assert_equal(token(f0),token(2*f0))
assert sha256(pred.read_bytes()).hexdigest()=="ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546"
j=np.load(pred);t=j['t'];o=t-H;y=j['y'].astype(bool);p=j['prior'];base=j['cut']
assert len(t)==43800 and t.max()<END and np.all(o%H==0)
trial=next(k for k in o if feat(B,k) is not None)
toy={q:B[q] for q in range(trial-6*H,trial,H)}
np.testing.assert_equal(feat(B,trial),feat({**toy,trial:(1e30,1e30)},trial))
del toy[trial-H];assert feat(toy,trial) is None
fb=[feat(B,k) for k in o]
ok=np.array([z is not None for z in fb])
fe=[feat(E,k) if 1577836800<=k and t[i]<1609459200 and k in E and t[i] in E else None for i,k in enumerate(o)]
tr=ok&np.array([z is not None for z in fe])
X=np.array([z if z is not None else np.zeros(5) for z in fb])
F=X[tr];G=np.array([fe[i] for i in np.flatnonzero(tr)])
Y=y[tr]; W=np.array([E[int(a)][1]<E[int(c)][1] for a,c in zip(o[tr],t[tr])])
odd=(o[tr]//86400%2)==1
DC=np.ones(len(Y))
U=np.where(odd[:,None],G,F)
def fit(A,B,weight):
    def reweight(w,Y):
        return np.where(Y,w/(2*w[Y].sum()),w/(2*w[~Y].sum()))
    mu=(A*weight[:,None]).sum(0)/weight.sum()
    sd=np.sqrt(((A-mu)**2*weight[:,None]).sum(0)/weight.sum())
    r0=np.c_[np.ones(len(A)),(A-mu)/np.where(sd>0,sd,1)]
    w=reweight(weight,B)
    def f(q):
        z=r0@q; c=q.copy();c[0]=0
        return float(w@(np.logaddexp(0,z)-B*z)+.03*(c@c)),r0.T@(w*(expit(z)-B))+.06*c
    m=minimize(f,np.zeros(6),method='BFGS',jac=True,tol=1e-10)
    assert m.success or np.linalg.norm(m.jac)<1e-7
    return ((X-mu)/np.where(sd>0,sd,1))@m.x[1:]
R={}
for n,A,B0,w in [('btc',F,Y,DC),('eth',G,W,DC),('mixed',U,np.where(odd,W,Y),DC),
                 ('both',np.vstack([F,G]),np.r_[Y,W],np.r_[DC,DC]*.5)]:
    z=fit(A,B0,w); q=base.copy()
    q[ok]=expit(logit(q[ok])+.25*z[ok])
    R[n]=q
m=o>=1609459200;Y0=y[m];B0=base[m];P0=p[m];h=(B0>P0)==Y0
wt=np.where(Y0,.5/sum(Y0),.5/sum(~Y0))
_,g=np.unique((o[m]+3*86400)//604800,return_inverse=True)
sel=np.random.default_rng(20261215).integers(g.max()+1,size=(4096,g.max()+1))
den=np.stack([np.bincount(g,weights=Y0),np.bincount(g,weights=~Y0)],axis=1)[sel].sum(1)
O=dict(n=int(sum(m)),qualified=int(sum(m&ok)),train=int(sum(tr)),eth_substituted=int(odd.sum()),eth_source_sha256=pins,
       eth_bad_rows=rejected,train_label_agreement=float((Y==W).mean()),cut=float(wt@h),cut_brier=float(np.square(B0-Y0).mean()))
for n,z in R.items():
    q=z[m];hit=(q>P0)==Y0;d=hit.astype(int)-h.astype(int)
    num=np.stack([np.bincount(g,weights=d*Y0),np.bincount(g,weights=d*~Y0)],axis=1)[sel].sum(1)
    O[n]=dict(ba=float(wt@hit),brier=float(np.square(q-Y0).mean()),fix=int(sum(d==1)),
              harm=int(sum(d==-1)),pp95=(100*np.quantile((num/den).mean(1),[.025,.975])).tolist())
print(json.dumps(O,indent=2))

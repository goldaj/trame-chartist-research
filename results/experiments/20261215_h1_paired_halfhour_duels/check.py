from pathlib import Path
import numpy as np,pandas as pd,json,sys,hashlib
from scipy.special import expit,logit
H=3600;M=300;END=1640995200
PINS={2020:'cf00dea50649de3d314e5884b86a36a9744ad8272f0825db0aa7f13389b5c532',
2021:'3e0a3d9f13ac913e0de20cc0d67e2104c434bb202e045a2638a59395928a2e70'}
p=Path(sys.argv[2]); assert hashlib.sha256(p.read_bytes()).hexdigest()=='ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546'
j=np.load(p);t=j['t'];o=t-H
assert len(t)==43800 and max(t)<END and np.all(o%H==0) and np.all(np.diff(o)>0)
def bank(yr):
    p=Path(sys.argv[1])/f'BTCUSD_bitstamp_1min_{yr}.csv.gz'
    assert hashlib.sha256(p.read_bytes()).hexdigest()==PINS[yr]
    d=pd.read_csv(p,usecols=['datetime_utc','open','close'])
    t=pd.to_datetime(d.datetime_utc,utc=True).to_numpy(dtype='datetime64[s]').astype('int64')
    assert np.all(t%60==0) and np.all(np.diff(t)>0) and max(t)<END
    val=np.log(d[['open','close']].to_numpy());assert np.isfinite(val).all()
    pairs=np.r_[0,np.flatnonzero(np.diff(t//M))+1,len(t)]
    i,k=pairs[:-1],pairs[1:]
    z=(k-i==5)&(t[i]%M==0)&(t[k-1]-t[i]==240)
    i,k=i[z],k[z]
    return dict(zip(t[i]+M,val[k-1,1]-val[i,0]))
def encode(r):
    a,b=r[:6],r[6:]; net=np.sign(np.sum(r))
    def vote(v):
        q=v-a;n1=sum(q>0);n2=sum(q<0)
        return 1 if n1>=4 and net==-1 else -1 if n2>=4 and net==1 else 0
    s=np.sign(np.sum(b)-np.sum(a))
    return vote(b),vote(np.roll(b,2)),int(s if net*s==-1 else 0)
assert encode(np.array([0]*4+[4,-100]+[1]*4+[-1,-1]))[:2]==(1,0) or encode(np.array([0]*4+[4,4]+[1,1,1,1,-1,-50]))[:2]==(1,0)
def token(book,t):
    tt=t-M*np.arange(12,0,-1)
    assert tt[-1]==t-M and tt[0]==t-H
    if not all(k in book for k in tt):return None
    return encode(np.asarray([book[k] for k in tt]))
f={t:1 for t in range(M,15*M,M)}
assert token(f,14*M)==token({**f,14*M:1000,15*M:1000},14*M)
del f[6*M];assert token(f,14*M) is None
def measure(o,y,prior,base,arms):
    hit=(base>prior)==y;wt=np.where(y,.5/sum(y),.5/sum(~y))
    _,g=np.unique((o+3*24*H)//(7*24*H),return_inverse=True)
    den=np.stack([np.bincount(g,weights=y),np.bincount(g,weights=~y)],axis=1)
    rng=np.random.default_rng(20261215)
    ix=rng.integers(len(den),size=(2000,len(den)));ds=den[ix].sum(1)
    ix,ds=ix[(ds>0).all(1)],ds[(ds>0).all(1)]
    R={}
    for k,s in arms.items():
        z=(s!=0)&((base>prior)!=(s>0))&(base!=prior)
        q=base.copy();q[z]=expit(2*logit(prior[z])-logit(np.clip(q[z],1e-10,1-1e-10)))
        ok=(q>prior)==y;diff=ok.astype(int)-hit.astype(int);assert np.all((diff!=0)==z)
        num=np.stack([np.bincount(g,weights=diff*y),np.bincount(g,weights=diff*~y)],axis=1)
        R[k]=dict(ba=float(wt@ok),brier=float(np.mean((q-y)**2)),fix=int(sum(diff==1)),harm=int(sum(diff==-1)),
              pp95=(100*np.quantile((num[ix].sum(1)/ds).mean(1),[.025,.975])).tolist())
    return dict(n=len(o),weeks=len(den),arms=R)
R={}; book=bank(2020)|bank(2021)
for yr in (2020,2021):
    m=o.astype('datetime64[s]').astype('datetime64[Y]').astype(int)+1970==yr
    obs=o[m];y=j['y'][m].astype(bool); p=j['prior'][m];q=j['cut'][m]
    S=[token(book,k) for k in obs];X=np.asarray([s if s is not None else (0,0,0) for s in S])
    both=(X[:,0]!=0)&(X[:,1]!=0)
    assert np.all(X[both,0]==X[both,1])
    arms={'CUT':np.zeros(len(obs)),'vote':X[:,0],'rotation':X[:,1],'net_contrast':X[:,2]}
    pair={k:v[both] for k,v in arms.items() if k!='net_contrast'}
    R[yr]=dict(qualified=sum(s is not None for s in S),activations={k:int(sum(v!=0)) for k,v in arms.items()},
       both_and_disagree=int(sum(both&(X[:,0]!=X[:,1]))),
       full=measure(obs,y,p,q,arms),paired=measure(obs[both],y[both],p[both],q[both],pair))
print(json.dumps(R,indent=2))

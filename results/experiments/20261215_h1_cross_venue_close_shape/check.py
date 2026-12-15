import csv, io, zipfile, json, hashlib, sys
from pathlib import Path
import numpy as np,pandas as pd
from scipy.special import expit,logit
H=3600;END=1640995200
PINS={2020:'cf00dea50649de3d314e5884b86a36a9744ad8272f0825db0aa7f13389b5c532',
2021:'3e0a3d9f13ac913e0de20cc0d67e2104c434bb202e045a2638a59395928a2e70'}
root=Path(sys.argv[1]); pred=Path(sys.argv[2])
def load_bs(y):
    f=root/'input'/f'BTCUSD_bitstamp_1min_{y}.csv.gz'
    assert hashlib.sha256(f.read_bytes()).hexdigest()==PINS[y]
    x=pd.read_csv(f,usecols=['datetime_utc','open','close','high','low'])
    t=pd.to_datetime(x.datetime_utc,utc=True).to_numpy(dtype='datetime64[s]').astype('int64')
    assert np.all(t%60==0) and np.all(np.diff(t)>0) and max(t)<END
    p=x[['open','close','high','low']].to_numpy()
    cuts=np.r_[0,np.flatnonzero(np.diff(t//H))+1,len(t)]
    out={}
    for l,r in zip(cuts,cuts[1:]):
        if r-l==60 and t[l]%H==0 and t[r-1]-t[l]==3540:
            out[int(t[l])+H]=(p[l,0],p[r-1,1],p[l:r,2].max(),p[l:r,3].min())
    return out
def load_bn(y):
    out={};pins={};rejected=0
    for m in range(1,13):
        f=root/'crossvenue02'/f'BTCUSDT-1h-{y}-{m:02}.zip';b=f.read_bytes()
        pin=Path(str(f)+'.CHECKSUM').read_text().split()[0].lower()
        assert hashlib.sha256(b).hexdigest()==pin
        pins[f.name]=pin
        with zipfile.ZipFile(io.BytesIO(b)) as z:
            names=[k for k in z.namelist() if k.endswith('.csv')];assert len(names)==1
            r=csv.reader(io.StringIO(z.read(names[0]).decode()))
            for q in r:
                if q[0].lower() in ('open_time','opentime'):continue
                a,c=int(q[0]),int(q[6])
                if a%(H*1000) or c!=a+H*1000-1:
                    rejected+=1
                    continue
                t=(c+1)//1000
                assert t<=END and t not in out
                out[t]=tuple(float(q[i]) for i in [1,4,2,3])
    return out,pins,rejected
def sign(x):return int(x>0)-int(x<0)
def shape(row):
    o,c,h,l=row;assert 0<l<=min(o,c)<=max(o,c)<=h
    return sign(c-o),sign(2*c-(h+l))
def token(o,x,y,delay):
    j=o-H-delay;assert j<=o-H
    if not(j in x and j in y):return None
    d,a=shape(x[j]);e,b=shape(y[j])
    return b if d*e==1 and a*b==-1 else 0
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
assert hashlib.sha256(pred.read_bytes()).hexdigest()=='ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546'
j=np.load(pred);t=j['t'];o=t-H
assert len(t)==43800 and max(t)<END and np.all(np.diff(t)>0) and np.all(o%H==0)
o0=8*H;f=(1.,1.4,1.5,.9);b=(1.,1.1,1.5,.9)
assert token(o0,{o0-H:f},{o0-H:b},0)==-1
assert token(o0,{o0-H:f,o0:b},{o0-H:b,o0:f},0)==-1
out={}
for yr in (2020,2021):
    x=load_bs(yr); z,pins,rejected=load_bn(yr)
    m=o.astype('datetime64[s]').astype('datetime64[Y]').astype(int)+1970==yr
    obs=o[m];y=j['y'][m].astype(bool); p=j['prior'][m];q=j['cut'][m]
    a=[token(k,x,z,0) for k in obs];l=[token(k,x,z,H) for k in obs]
    both=np.asarray([u is not None and v is not None for u,v in zip(a,l)])
    a=np.asarray([v or 0 for v in a]);l=np.asarray([v or 0 for v in l])
    arms={'CUT':np.zeros(len(obs)),'binance':a,'bitstamp':-a,'lag':l}
    out[yr]=dict(noncanonical_binance_rows=rejected,eligible=int(sum(both)),activated=int(sum(a!=0)),activated_paired=int(sum(both&(a!=0))),
        full=measure(obs,y,p,q,{k:arms[k] for k in ('CUT','binance','bitstamp')}),
        paired=measure(obs[both],y[both],p[both],q[both],{k:v[both] for k,v in arms.items()}),source_sha256=pins)
print(json.dumps(out,indent=2))

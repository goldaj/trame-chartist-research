from datetime import datetime, timedelta, timezone
from zoneinfo import ZoneInfo
from pathlib import Path
from collections import Counter
import csv, io, zipfile, json, hashlib, sys, numpy as np
from scipy.special import expit,logit
H=3600;D=24*H
EST=timezone(timedelta(hours=-5));NY=ZoneInfo('America/New_York');TK=ZoneInfo('Asia/Tokyo')
PIN=['2ce7a9dc44ae0abb24d2142546e237fc34686d9f40b941ea9516a6217d9e8bee','604d3eab8975be93004cdb7161aaafb24dab320136b61c7f686ab9b059babc81']
def stamp(x): return int(x.timestamp())
def years():
    values={}
    for yr,sha in zip((2020,2021),PIN):
        p=Path(sys.argv[1])/f'USDJPY-M1-{yr}.zip'
        assert hashlib.sha256(p.read_bytes()).hexdigest()==sha
        with zipfile.ZipFile(p) as z:
            names=[a for a in z.namelist() if a.endswith('.csv')]; assert len(names)==1
            with z.open(names[0]) as f:
                for r in csv.reader(io.TextIOWrapper(f),delimiter=';'):
                    s=r[0]; hh=f'{s[:4]}-{s[4:6]}-{s[6:8]}T{s[9:11]}:{s[11:13]}:{s[13:]}'
                    t=stamp(datetime.fromisoformat(hh).replace(tzinfo=EST))
                    v=float(r[4]);assert t%60==0 and v>0
                    if t>=1640995200:continue
                    assert t not in values or values[t]==v
                    values[t]=v
    return values
def jet(v,o):
    d=datetime.fromtimestamp(o-D,tz=timezone.utc)
    out=[]
    for zone,hour in ((TK,17),(NY,16)):
        later=d.replace(hour=hour,tzinfo=zone); earlier=later-timedelta(days=1)
        a,b=stamp(earlier),stamp(later)
        assert a<b<=o-60
        if b-a!=D or not all(t-k*60 in v for t in (a,b) for k in range(1,6)):
            return None
        u,w=v[b-60],v[a-60];out.append(int(u>w)-int(u<w))
    return out
def metrics(o,y,prior,base,dst):
    hit=(base>prior)==y
    _,g=np.unique(o.astype('datetime64[s]').astype('datetime64[M]'),return_inverse=True)
    wt=np.where(y,.5/sum(y),.5/sum(~y))
    stats={}; den=np.stack([np.bincount(g,weights=y),np.bincount(g,weights=~y)],axis=1)
    rng=np.random.default_rng(20261215)
    ix=rng.integers(len(den),size=(2000,len(den)));ds=den[ix].sum(1)
    ix,ds=ix[(ds>0).all(1)],ds[(ds>0).all(1)]
    for k,q in dst.items():
        p=base.copy();changed=q!=0
        p[changed]=expit(2*logit(prior[changed])-logit(np.clip(p[changed],1e-10,1-1e-10)))
        assert np.all(((p>prior)!=(base>prior))==changed)
        ok=(p>prior)==y;diff=ok.astype(int)-hit.astype(int)
        num=np.stack([np.bincount(g,weights=diff*y),np.bincount(g,weights=diff*~y)],axis=1)
        boots=(num[ix].sum(1)/ds).mean(1)
        stats[k]=dict(ba=float(wt@ok),brier=float(np.mean((p-y)**2)),fix=int((ok&~hit).sum()),harm=int((hit&~ok).sum()),
            pp95=(100*np.quantile(boots,[.025,.975])).tolist())
    return dict(n=len(o),months=len(den),arms=stats)
v=years()
p=Path(sys.argv[2])
assert hashlib.sha256(p.read_bytes()).hexdigest()=='2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383'
j=np.load(p);t=j['t'];o=t-D;assert np.all(o%D==0) and max(t)<1640995200
ans={}
for yr in (2020,2021):
    a=stamp(datetime(yr,1,1,tzinfo=timezone.utc)); z=stamp(datetime(yr+1,1,1,tzinfo=timezone.utc))
    m=(o>=a)&(o<z);oo=o[m]; y=j['y'][m].astype(bool);p=j['prior'][m];q=j['additive'][m]
    s=[jet(v,int(x)) for x in oo]; l=[jet(v,int(x-D)) for x in oo]
    both=np.asarray([u is not None and w is not None for u,w in zip(s,l)])
    def arm(rows,k):
        score=[]
        for i,x in enumerate(rows):
            if x is None or x[0]*x[1]!=-1:score.append(0);continue
            score.append(int((x[k]==1)!=(q[i]>p[i]) and q[i]!=p[i]))
        return np.array(score)
    arms=dict(TWIN=np.zeros(len(y),dtype=int),NY=arm(s,1),TK=arm(s,0),lag_NY=arm(l,1))
    ans[yr]=dict(qualified=sum(u is not None for u in s),clash=sum(u is not None and u[0]*u[1]==-1 for u in s),
        full=metrics(oo,y,p,q,{k:arms[k] for k in ('TWIN','NY','TK')}),
        matched=metrics(oo[both],y[both],p[both],q[both],{k:a[both] for k,a in arms.items()}))
print(json.dumps(ans,indent=2))

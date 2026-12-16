import sys,json,pathlib,hashlib
import numpy as np
import pandas as pd
from fractions import Fraction
def sha(x):return hashlib.sha256(x).hexdigest()
def st(x):return int(np.datetime64(x,'D').astype(int))
src=pathlib.Path(sys.argv[1]).resolve(); sys.path.insert(0,str(src))
for name,pin in [('s3r_d1/twin','8571b4ed52f86c73862a20a78ff81c383ca65f381c4b1d2c72864fb7f9ad306d'),
  ('s3r_d1/compass_d1','88660a25269dd9a0769243b245bfcc5deb745a2556f3f4a99213af0e20b0dc0b'),('s3r_exotic/orbit','1f263ac5781e8da14844a33aa5bbce2378381b9065440afeafa521dc8338fde7')]:
    assert sha((src/'research'/f'{name}.py').read_bytes())==pin
from research.s3r_d1.twin import daily,cohort,encode,ridge,check
check()
pins='432471ba212041fedae0edeceffc18b71eb3cdfd60b2a75a59dd92a2de2e3b60 73050e76f337b5dcb6f9580cc02be81847198a2e34a22e94128cbe42ffcbf6e0 e5b3cc33ea278777052e7ca405eb7d937571df40dd48fe9fd2ae46e69699b8c3 c8cd9b559355101b5c7d17d55e6334c9c243c022efadb692356f4fb2693d7335'.split()
hh=[];pp=[];vv=[];inventory={}
D=86400
for yr,h in zip(range(2013,2017),pins):
    f=src/'input'/f'BTCUSD_bitstamp_1min_{yr}.csv.gz';assert sha(f.read_bytes())==h
    a=pd.read_csv(f,usecols=['datetime_utc','close','volume'])
    t0=pd.to_datetime(a.datetime_utc,utc=True).astype('int64').to_numpy()//10**9
    assert np.all(t0%60==0) and np.all(np.diff(t0)>0) and np.all((t0>=st(str(yr))*D)&(t0<st(str(yr+1))*D))
    keep=np.isfinite(a.close)&np.isfinite(a.volume)&(a.close>0)&(a.volume>=0)
    a=a.assign(hour=(t0//3600)*3600).loc[keep]
    g=a.groupby('hour',sort=True).agg(n=('close','size'),price=('close','last'),volume=('volume','sum'))
    g=g.loc[g.n==60]
    inventory[str(yr)]={'qualified_hours':len(g),'minute_rows':len(t0)}
    hh.append(g.index.to_numpy());pp.append(g.price.to_numpy());vv.append(g.volume.to_numpy())
hours,prices,volumes=map(np.concatenate,(hh,pp,vv))
dt,pc=daily(hours,prices);dv,pv=daily(hours,volumes)
np.testing.assert_array_equal(dt,dv)
ix=cohort(dt)
labels=pc[ix+1,-1]>pc[ix,-1]; target=dt[ix+1]
X=encode(dt,pc,ix,pv)['additive']
train=target<(st('2016')-20)*D;tst=(target>=st('2016')*D)&(target<st('2017')*D)
assert train.sum()>250 and tst.sum()>60
assert target[train].max()+20*D<target[tst].min()
t,y=target[tst],labels[tst];base=ridge(X[train],X[tst],labels[train])>np.mean(labels[train]);o=t//D-1
assert np.all(np.diff(o)>0)
def series(name,h):
    f=src/'macro_sources'/f'{name}_2015_2021.csv';assert sha(f.read_bytes())==h
    a=np.genfromtxt(f,delimiter=',',dtype=str,skip_header=1)
    d=a[:,0].astype('datetime64[D]').astype(int);v=a[:,1].astype(float)
    assert np.all(np.diff(d)>0) and np.all((d>=st('2015'))&(d<st('2022'))&((d+3)%7<5))
    assert np.all(np.isfinite(v)&(v>0))
    return dict(zip(d,v))
a=series('vix','89240e92f156d99b81dae156c1affd4b7842467dc7db1bfc96378255250f7679')
b=series('vix3m','fd702d6da77b84d564b2ebd49e9b436b01980800c4663e188fbdff1069dd5853')
days=np.array(sorted(a.keys()&b.keys()));sgn=np.array([np.sign(a[d]-b[d]) for d in days])
M={d+2:i for i,d in enumerate(days) if i>=7 and np.all(np.diff(days[i-7:i+1])<=7)}
eligible=np.array([d in M for d in o],bool)
def event(i):
    x=sgn[i]
    return x if x!=0 and np.all(sgn[i-5:i]==-x) else 0
arms={k:base.copy() for k in ('pulse','earlier_pulse','level')}
act={k:np.zeros(len(t),bool) for k in arms}
for j,d in enumerate(o):
    if d not in M:continue
    i=M[d];assert days[i]+2<=d
    for k,c in zip(arms,(event(i),event(i-2),sgn[i])):
        if c:arms[k][j]=c<0;act[k][j]=True
def ba(w,m):
    return sum(Fraction(int((m&w&(y==c)).sum()),2*int((m&(y==c)).sum())) for c in (0,1))
def metrics(p,m):
    w=p==y;return {'n':int(m.sum()),'ba':float(ba(w,m)),
        'repairs':int((w&(base!=y)&m).sum()),'harms':int((~w&(base==y)&m).sum()),
        'menu_oracle':float(ba(w|(base==y),m))}
slices={'all':np.ones(len(t),bool),'eligible':eligible}
res={'archive':inventory,'train':int(train.sum()),'first_target':str(np.datetime64(int(t.min()),'s')),'last_target':str(np.datetime64(int(t.max()),'s')),'source_sessions':len(days),'eligible':int(eligible.sum()),'base':{k:metrics(base,m) for k,m in slices.items()},'arms':{}}
for k,p0 in arms.items():
    res['arms'][k]={'activation':int(act[k].sum()),'flips':int((p0!=base).sum()),**{n:metrics(p0,m) for n,m in slices.items()}}
mon=o.astype('datetime64[D]').astype('datetime64[M]')
groups=[np.flatnonzero(eligible&(mon==k)&(base==b)) for k in np.unique(mon) for b in (0,1)]
flips=arms['pulse']!=base
groups=[g for g in groups if flips[g].any()]
rng=np.random.default_rng(20261216)
pts=[];n=int(y.sum());m=len(y)-n
# Weight each correct class-0 under common denominator 2*n*m by n; class-1 by m.
wt=np.where(y,m,n);sign=wt*np.where(base==y,-1,1)
obs=int(sign@flips)
for _ in range(2048):
    z0=np.zeros_like(flips)
    for g in groups:z0[g]=np.roll(flips[g],rng.integers(len(g)))
    assert z0.sum()==flips.sum()
    pts.append(int(sign@z0))
res['placebo']={'obs_delta':obs/(2*n*m),'median_delta':float(np.median(pts)/(2*n*m)),
    'p95_delta':float(np.quantile(pts,.95)/(2*n*m)),'count_ge':int(np.sum(np.asarray(pts)>=obs)),
    'draws':len(pts)}
print(json.dumps(res,indent=2,sort_keys=True))

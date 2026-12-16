import sys,json,pathlib,hashlib
import numpy as np
from fractions import Fraction
def sha(x):return hashlib.sha256(x).hexdigest()
def st(x):return int(np.datetime64(x,'D').astype(int))
src=pathlib.Path(sys.argv[1])
ref=src/'daily39/private_predictions.npz'
assert sha(ref.read_bytes())=='2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383'
with np.load(ref,allow_pickle=False) as q:t,y,prior,pred=[q[k] for k in ('t','y','prior','additive')]
assert len(t)==1826 and list(np.bincount(y.astype(int)))==[843,983] and t.max()<st('2022')*86400
y=y.astype(bool);base=pred>prior;o=t//86400-1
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
slices={'all':np.ones(len(t),bool),'2020':(o>=st('2020'))&(o<st('2021')),'2021':o>=st('2021'),'eligible':eligible}
res={'source_sessions':len(days),'eligible':int(eligible.sum()),'base':{k:metrics(base,m) for k,m in slices.items()},'arms':{}}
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

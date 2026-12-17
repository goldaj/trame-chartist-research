"""Diagnostic matched time-origin draws for the previously frozen J+1 rule."""
import hashlib, json, math, sys
import numpy as np
z=np.load(sys.argv[1])
h=hashlib.sha256()
for k in z.files:h.update(k.encode());h.update(z[k].tobytes())
assert h.hexdigest()=='9b43ac67c01ec84a4d53fdd4f680b07df83ead3fe0014b1d3eb5f09295ceb7a0'
t=z['t']; y=z['y'].astype(bool); base=z['additive']>z['prior']; cand=z['delayed']>z['prior']
def at(i):return np.datetime64(f'{i}-01-01','s').astype('int64')
assert t.min()>=at(2017) and t.max()<at(2022)
tr=t<at(2020); te=~tr
margin=np.abs(z['additive']-z['prior'])
hi=margin>np.median(margin[tr]); pre=np.roll(base,1)
contiguous=np.r_[False,np.diff(t)==86400]
pool=te&contiguous&(base!=cand)
event=pool & (base!=pre) & ~(np.roll(base!=cand,1))
assert event.sum()==26
ys=[(t>=at(i))&(t<at(i+1)) for i in [2020,2021]]
strata=[a&(base==b)&(hi==c) for a in ys for b in (False,True) for c in (False,True)]
assert np.array_equal(np.sum(strata,axis=0),te.astype(int))
delta=np.where(base==y,-1,1)*np.where(y,50/(te&y).sum(),50/(te&~y).sum())
obs=float(delta[event].sum())
def cap(source,seed):
    rng=np.random.default_rng(seed)
    pools=[np.flatnonzero(source&s) for s in strata]
    counts=[int((event&s).sum()) for s in strata]
    assert all(len(q)>=k for q,k in zip(pools,counts))
    unique=set(); values=[]
    for _ in range(4096):
        u=tuple(sorted(int(v) for q,k in zip(pools,counts) if k for v in rng.choice(q,k,replace=False)))
        unique.add(u);values.append(float(delta[list(u)].sum()))
    return dict(pools=[len(q) for q in pools],stratum_counts=counts,unique_draws=len(unique),
                distinct_allocations=math.prod(math.comb(len(q),k) for q,k in zip(pools,counts)),
                equal_or_higher=int(np.sum(np.asarray(values)>=obs-1e-12)),
                draw_quantiles=np.quantile(values,[.025,.5,.975]).tolist())
def rh(m):
    return [int((m&event&(base!=y)).sum()),int((m&event&(base==y)).sum())]
print(json.dumps(dict(observed_delta=obs,by_year=[rh(a) for a in ys],by_base_prediction=[rh(base==b) for b in (False,True)],
    broad=cap(pool,31217),change_only=cap(pool&(base!=pre),31218)),indent=2))

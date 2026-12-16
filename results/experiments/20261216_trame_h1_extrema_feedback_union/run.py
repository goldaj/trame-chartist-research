from pathlib import Path
import contextlib,io,sys,runpy,hashlib,json
import numpy as np
def gitblob(b):return hashlib.sha1(f'blob {len(b)}\0'.encode()+b).hexdigest()
original=sys.argv
def get(path,pin):
    assert gitblob(Path(path).read_bytes())==pin
    with contextlib.redirect_stdout(io.StringIO()):
        try:
            sys.argv=[path,original[3]]
            return runpy.run_path(path)
        finally: sys.argv=original
e=get(argv1:=original[1],'4b0f61297b876e1b30928a77201195865433aae7')
f=get(argv2:=original[2],'1e9199f1067cc8c242fe6c5b87981a0783056fdd')
t,y,q,p=[e[k] for k in ('t','y','q','p')];m=e['te']
for k in ('t','y','q','p'):np.testing.assert_array_equal(e[k],f[k])
np.testing.assert_array_equal(m,f['test']);assert np.sum(m)==17520 and t.max()<1640995200
a=e['fits']['ordered'][0][m]>=p[m]; b=f['runs']['eth_fresh_online'][0][m]>=p[m]; c=f['runs']['btc_online'][0][m]>=p[m]
def sha(a):return hashlib.sha256(a.tobytes()).hexdigest()
assert sha(a)=='737261c2d7b6572817ca62782cc0e176148b05821da85090af916843c685ceb7'
assert sha(b)=='bd2ffe77f3c36347e8f61e4aff6c9b269a3228d88521abe41c8a86a3629ad629'
assert sha(c)=='40aaaf081168af1ca9e4a465461e3a98abb8bb6925ad16a99c9dba609ca6c479'
base=(q>=p)[m];y=y[m].astype(bool)
month=t[m].astype('datetime64[s]').astype('datetime64[M]')
A=(a==y)&(base!=y);miss=(base!=y)
wt=np.where(y,.5/sum(y),.5/sum(~y)); score=lambda z:float(wt@z)
rng=np.random.default_rng(20261216)
groups=[np.flatnonzero((month==k)&(base==v)&f['ok'][m]) for k in np.unique(month) for v in (0,1)]
support=~A&miss
res={'base':score(~miss),'bounds_A':score(~miss|A),'repair_A':int(A.sum()),'arms':{}}
for k,z in [('B_ETH',b),('C_BTC',c)]:
    flips=z!=base
    assert np.all(f['ok'][m]|~flips)
    G=[g for g in groups if flips[g].any()]
    benefit=flips&support
    obs=score(benefit)
    results=[];n=[]
    for _ in range(2048):
        random=np.zeros_like(flips)
        for g in G: random[g]=np.roll(flips[g],rng.integers(len(g)))
        assert np.sum(random)==np.sum(flips)
        results.append(score(random&support));n.append(int((random&support).sum()))
    out={'flips':int(flips.sum()),'candidate_ba':score(z==y),'unique_repairs':int(benefit.sum()),
         'candidate_only_oracle':score(~miss|flips),'union_oracle':score(~miss|A|flips),
         'standalone_fixes':int((flips&miss).sum()),'standalone_harms':int((flips&~miss).sum()),
         'gain_over_A':obs,'p95_gain':float(np.quantile(results,.95)),'matched_median_repairs':float(np.median(n)),
         'matched_ge':int(np.sum(np.asarray(results)>=obs-1e-14)),
         'repairs_vs_A_by_year':{s:int((benefit&(month.astype('datetime64[Y]')==np.datetime64(s,'Y'))).sum()) for s in ['2020','2021']}}
    res['arms'][k]=out
print(json.dumps(res,indent=2,sort_keys=True))

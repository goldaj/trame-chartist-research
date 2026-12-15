from pathlib import Path
from itertools import product
import sys
src=Path(sys.argv[3]).read_text()
assert '\ndef sign(' in src
exec(compile(src.split('\ndef sign(',1)[0],sys.argv[3],'exec'))
assert hashlib.sha256(pred.read_bytes()).hexdigest()=='ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546'
j=np.load(pred);T=j['t'];O=T-H
assert len(T)==43800 and max(T)<END and np.all(O%H==0)
a={};b={}
for y in (2020,2021):
    a.update(load_bs(y));b.update(load_bn(y)[0])
def cm(sc,y):return np.bincount(y.astype(int)*2+sc,minlength=4).reshape(2,2)
def ba(m):return float((m[0,0]/sum(m[0])+m[1,1]/sum(m[1]))/2)
def fast(y,p,k):
    lo=np.where(k&(y==p),~y,y)
    hi=np.where(k&(y!=p),~y,y)
    return ba(cm(p,lo)),ba(cm(p,hi))
rng=np.random.default_rng(20261215)
for _ in range(128):
    p=rng.random(8)<.5;y=np.r_[False,True,rng.random(6)<.5]
    k=np.r_[False,False,rng.random(6)<.5]
    vals=[]
    for s in product((False,True),repeat=int(sum(k))):
        x=y.copy();x[k]^=np.asarray(s,dtype=bool)
        vals.append(ba(cm(p,x)))
    assert fast(y,p,k)==(min(vals),max(vals))
R={}
for yr in (2020,2021,'all'):
    age=O.astype('datetime64[s]').astype('datetime64[Y]').astype(int)+1970
    m=np.isin(age,[2020,2021]) if yr=='all' else age==yr
    I=np.flatnonzero(m)
    i=np.asarray([k for k in I if O[k] in a and T[k] in a and O[k] in b and T[k] in b])
    f,l=np.c_[[a[int(O[k])][1] for k in i],[a[int(T[k])][1] for k in i]].T
    h,z=np.c_[[b[int(O[k])][1] for k in i],[b[int(T[k])][1] for k in i]].T
    exact=j['y'][i].astype(bool)==(l>f)
    missed=int(sum(~exact))
    i,f,l,h,z=[x[exact] for x in (i,f,l,h,z)]
    r=np.log(l)-np.log(f)
    s=np.log(z)-np.log(h)
    drift=np.log(z/l)-np.log(h/f);np.testing.assert_allclose(s-r,drift,atol=5e-14)
    y=j['y'][i].astype(bool)
    tt=s>0
    q=j['cut'][i];p=j['prior'][i];ps=q>p
    bad=(tt!=y)
    sure=np.abs(r)>np.abs(drift)+1e-14; assert not np.any(sure&bad)
    bucket=np.digitize(np.abs(r)*1e4,[1,5,10],right=True)
    lo,hi=fast(y,ps,bad)
    R[yr]=dict(archive_n=int(sum(m)),n=len(i),reconstruction_mismatch=missed,
         discordant=int(sum(bad)),component_guard=int(sure.sum()),
         zero_bitstamp=int(sum(l==f)),zero_binance=int(sum(z==h)),most_abs_bitstamp_bps=float(np.max(np.abs(r[bad]))*1e4) if bad.any() else None,
         by_bucket=[dict(n=int(sum(bucket==k)),discordant=int(sum(bad&(bucket==k)))) for k in range(4)],
         ba_true=ba(cm(ps,y)),ba_binance=ba(cm(ps,tt)),subsets_ba_low=lo,subsets_ba_high=hi)
print(json.dumps(R,indent=2))

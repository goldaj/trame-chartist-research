from pathlib import Path
from itertools import product
import sys
src=Path(sys.argv[3]).read_text()
assert '\ndef sign(' in src
exec(compile(src.split('\ndef sign(',1)[0],sys.argv[3],'exec'))
D=24*H
assert hashlib.sha256(pred.read_bytes()).hexdigest()=='2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383'
j=np.load(pred);T=j['t'];O=T-D
assert len(T)==1826 and max(T)<END and np.all(O%D==0)
a={};b={}
for y in (2020,2021):
    a.update(load_bs(y));b.update(load_bn(y)[0])
def cm(sc,y):
    return np.bincount(y.astype(int)*2+sc,minlength=4).reshape(2,2)
def ba(m):
    return float((m[0,0]/sum(m[0])+m[1,1]/sum(m[1]))/2)
def bounds(M,U):
    vals=[]
    for x in product(*(range(v+1) for v in U.ravel())):
        w=np.asarray(x).reshape(2,2)
        c=M-w+w[::-1]
        if (c.sum(1)>0).all(): vals.append(ba(c))
    return min(vals),max(vals),len(vals)
m=np.array([[2,1],[1,2]]);v=np.array([[1,0],[0,0]])
assert np.allclose(bounds(m,v)[:2],[.5,.6666666666666666])
R={}
for yr in (2020,2021,'all'):
    age=O.astype('datetime64[s]').astype('datetime64[Y]').astype(int)+1970
    m=np.isin(age,[2020,2021]) if yr=='all' else age==yr
    I=np.flatnonzero(m)
    i=np.asarray([k for k in I if O[k] in a and T[k] in a and O[k] in b and T[k] in b])
    f,l=np.c_[[a[int(O[k])][1] for k in i],[a[int(T[k])][1] for k in i]].T
    h,z=np.c_[[b[int(O[k])][1] for k in i],[b[int(T[k])][1] for k in i]].T
    r=np.log(l)-np.log(f)
    s=np.log(z)-np.log(h)
    drift=np.log(z/l)-np.log(h/f);np.testing.assert_allclose(s-r,drift,atol=5e-14)
    y=j['y'][i].astype(bool)
    tt=s>0
    assert np.array_equal(y,l>f)
    q=j['additive'][i];p=j['prior'][i];ps=q>p
    bad=(tt!=y)
    sure=np.abs(r)>np.abs(drift)+1e-14;assert not np.any(sure&bad)
    bucket=np.digitize(np.abs(r)*1e4,[10,50],right=True)
    lo,hi,c=bounds(cm(ps,y),cm(ps[bad],y[bad]))
    R[yr]=dict(archive_n=int(sum(m)),n=len(i),discordant=int(sum(bad)),component_guard=int(sure.sum()),
         zero_bitstamp=int(sum(l==f)),zero_binance=int(sum(z==h)),most_abs_bitstamp_bps=float(np.max(np.abs(r[bad]))*1e4) if bad.any() else None,
         by_bucket=[dict(n=int(sum(bucket==k)),discordant=int(sum(bad&(bucket==k)))) for k in range(3)],
         ba_true=ba(cm(ps,y)),ba_binance=ba(cm(ps,tt)),subsets_ba_low=lo,subsets_ba_high=hi,subsets_aggregate_configs=c)
print(json.dumps(R,indent=2))

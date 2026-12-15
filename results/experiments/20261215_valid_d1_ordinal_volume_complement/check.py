import sys,json,hashlib
from pathlib import Path
import numpy as np
from sklearn.metrics import balanced_accuracy_score
checks=('a4b10e4c280b3aa769d9670172ee51ec592d7ab07df883896f23e30341443a04','b256806cc32884ba4147b05f22a9c5f908698b8b2b1e34c6579a2536ea8f9ca6')
paths=sys.argv[4:];del sys.argv[4:]
def run(path,sha):
    src=Path(path).read_bytes().rstrip(b'\n')+b'\n'
    assert hashlib.sha256(src).hexdigest()==sha
    d={};exec(compile(src.decode().split("out={'n_train'",1)[0],path,'exec'),d);return d
def audit(y,a,b,c):
    ah=a==y;bh=b==y;ch=c==y
    w=np.where(y,.5/sum(y),.5/sum(~y));assert abs(w.sum()-1)<1e-12
    lost=~ah;u=lost&~bh&ch
    assert np.array_equal(u,lost&(a==b)&ch)
    ar=np.random.default_rng(20261215)
    values=np.zeros(2000)
    for k in (False,True):
        i=np.flatnonzero(lost&(y==k))
        if not len(i):continue
        rolls=ar.integers(len(i),size=2000)
        values+=np.array([np.sum(w[i]*~bh[i]*np.roll(ch[i],j)) for j in rolls])
    return dict(base=float(w[ah].sum()),ordinal=float(w[bh].sum()),anchor=float(w[ch].sum()),oracle_ordinal=float(w[ah|bh].sum()),
      oracle_anchor=float(w[ah|ch].sum()),oracle_all=float(w[ah|bh|ch].sum()),both_repairs=int(sum(lost&bh&ch)),all_wrong=int(sum(lost&~bh&~ch)),
      unique_ord=int(sum(lost&bh&~ch)),unique_anchor=int(sum(u)),unique_anchor_pp=float(100*w[u].sum()),null_pp=(100*np.quantile(values,[.025,.5,.975])).tolist())
y=np.array([0,0,0,0,1,1,1,1],bool); a=~y;b=a.copy();c=a.copy();b[0:2]=y[0:2];c[1:3]=y[1:3]
q=audit(y,a,b,c)
assert q['both_repairs']==1 and q['unique_anchor']==1 and q['oracle_all']==.375 and q['all_wrong']==5
d,e=(run(p,h) for p,h in zip(paths,checks))
for k in ('t','o','y','p','base'):np.testing.assert_equal(d[k],e[k])
out={}
for yr in (2020,2021):
    m=d['years']==yr;p=d['p'][m];y=d['y'][m]
    f=audit(y,d['base'][m]>p,d['arms']['ordinal'][m]>p,e['arms']['volume_anchor'][m]>p)
    assert abs(f['base']-balanced_accuracy_score(y,d['base'][m]>p))<1e-12
    out[yr]=f
print(json.dumps(out,indent=2))

import json
from hashlib import sha256
from pathlib import Path
import numpy as np
pa=Path('tmp-h1-cut-pre2017/a.npz')
pb=Path('exotic719/a/private_predictions.npz')
assert sha256(pb.read_bytes()).hexdigest()=='3503b24d8cf317747c573d68e1611e99f043141a62ab2131df1ddf0f4af2c55e'
with np.load(pa) as z:
    hw=sha256()
    for k in ('t','y','prior','cut'):
        hw.update(k.encode());hw.update(z[k].tobytes())
    assert hw.hexdigest()=='47900572aa3a52c0a0f185d316a85e720b84fd48867b49639f3389481a066d37'
    t,y,p,c=(z[k] for k in ('t','y','prior','cut'))
assert len(t)==25391 and t.max()<int(np.datetime64('2017','s').astype(int)) and np.all(np.diff(t)>0)
y=y.astype(bool)
with np.load(pb) as z:
    _,a,b=np.intersect1d(t,z['t_train'],return_indices=True)
    assert np.array_equal(a,np.arange(len(t))) and np.array_equal(y,z['y_train'][b])
    q,r=z['prior_train'][b],z['ranks'][b]
cut=c>p; ranks=r>q
weak=np.abs(c-p)<=.01
strong=np.abs(r-q)>=.02
from fractions import Fraction as F
from math import ceil
count=[int((y==i).sum()) for i in [0,1]]
wt=[F(1,2*k) for k in count]
W=lambda m:sum(wt[i]*int((m&(y==i)).sum()) for i in [0,1])
need=F(3,5)-W(cut==y);assert need>0
result={}
for name,gate in {'CUTweak':weak,'RANKSstrong':strong,'both':weak&strong}.items():
    selected=gate&(ranks!=cut)
    repair=W(selected&(y!=cut));harm=W(selected&(y==cut))
    outside=gate&~selected&(y!=cut)
    deficit=max(need-repair,F(0))
    remaining=deficit; additions=0
    for i in sorted(range(2),key=lambda j:-wt[j]):
        n=min(int((outside&(y==i)).sum()),ceil(remaining/wt[i]))
        additions+=n;remaining=max(remaining-n*wt[i],F(0))
    assert remaining==0
    result[name]=dict(repair=float(repair),harm=float(harm),min_capture=[float((need+f*harm)/repair) for f in [F(0),F(1,10),F(1,4),F(1,2)]], max_harm_if_all_repairs=float((repair-need)/harm), minimum_extra=additions, outside_by_class=[int((outside&(y==i)).sum()) for i in [0,1]], available_decision_nearby_but_agree=int(outside.sum()))
print(json.dumps(dict(neutral_base=float(F(3,5)-need),need=float(need),classes=count,result=result),sort_keys=True))

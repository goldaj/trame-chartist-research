import runpy,sys,contextlib,io,pathlib,json,math,hashlib
import numpy as np
from fractions import Fraction
def sha(x):return hashlib.sha256(x).hexdigest()
rp=pathlib.Path(sys.argv.pop(1)); review=pathlib.Path(sys.argv.pop(1))
assert sha(rp.read_bytes())=='f80b98ca977e20d333401204f96a105831864b11241e632529b1b84163b729ae'
with contextlib.redirect_stdout(io.StringIO()) as buff:
    z=runpy.run_path(str(rp))
assert json.loads(buff.getvalue())==json.loads(review.read_bytes())
y,t,ok,test=[z[j] for j in ('y','t','ok','test')]
base=z['base'];p=z['p'];ans={}
keys=['basis','bitstamp','stale'];fixes=np.stack([((z['fits'][k][0]>=p)==y)&~base for k in keys])
code=np.sum(fixes*(1<<np.arange(3)[:,None]),axis=0)
assert ((code==0)|ok).all()
def score(filt,win):
    return sum(Fraction(int((filt&win&(y==k)).sum()),2*int((filt&(y==k)).sum())) for k in (0,1))
for k,co in [('all',test),('2020',test&(t<z['stamp']('2021'))),('2021',test&(t>=z['stamp']('2021'))),('new_only',z['add'])]:
    ns=[int((co&(y==q)).sum()) for q in (0,1)]
    b=score(co,base);u=score(co,base|(code!=0));c=score(co,base|ok)
    # Minimum further perfect fixes at the most valuable single class; necessary, not sufficient.
    need=math.ceil(max(0,Fraction(3,5)-u)*2*min(ns))
    assert b<=u<=c
    ans[k]={'n':sum(ns),'n_by_y':ns,'cut':float(b),'votes_oracle':float(u),'coverage_only_oracle':float(c),
            'min_additional_perfect_fixes':need,'eligible_misses':int((co&ok&~base).sum()),
            'pattern_counts':{str(j):[int((co&(code==j)&(y==q)).sum()) for q in (0,1)] for j in range(1,8)}}
    for i,arm in enumerate(keys):
        if k=='all':assert int((co&fixes[i]).sum())==z['result']['arms'][arm]['metrics']['all']['repairs']
print(json.dumps({'bit0':keys[0],'bit1':keys[1],'bit2':keys[2],'slices':ans},indent=2,sort_keys=True))

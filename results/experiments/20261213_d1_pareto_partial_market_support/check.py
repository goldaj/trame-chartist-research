from pathlib import Path
from hashlib import sha256
from datetime import datetime
import csv,gzip,json
import numpy as np
from research.s3r_d1 import twin as tw
from research.s3r_d1.compass_d1 import daily,cohort,DAY
from research.s3r_exotic.orbit import ridge
from research.s3r_exotic.dr8 import files,SOURCE

P=files(Path('input'),'H1')[0]
assert sha256(P.read_bytes()).hexdigest()==SOURCE
cut=int(np.datetime64('2022-01-01','s').astype(int))
t=[]; v=[]; c=[]
with gzip.open(P,'rt',encoding='utf-8',newline='') as f:
    rows=csv.reader(f)
    assert next(rows)[:6]==['datetime_utc','open','high','low','close','volume']
    for row in rows:
        if row[0][:4]>='2022':break
        q=int(datetime.fromisoformat(row[0]).timestamp())
        assert row[0].endswith('+00:00') and q%3600==0 and (not t or t[-1]<q)
        t.append(q);c.append(float(row[4]));v.append(float(row[5]))
dt,x=daily(np.asarray(t),np.asarray(c)); vt,vv=daily(np.asarray(t),np.asarray(v))
assert np.array_equal(dt,vt) and np.all(x>0) and np.all(vv>=0)
i=cohort(dt); i=i[dt[i+1]<cut]
when=dt[i+1]
y=x[i+1,-1]>x[i,-1]
amp=abs(np.log(x[i+1,-1]/x[i,-1]))

def first(w):
    f=[];best=(-1,-1);pa=fu=0
    for i,(a,b) in enumerate(w,1):
        a,b=int(a),int(b)
        if any(c>=a and d>=b for c,d in f): continue
        left=[(c,d) for c,d in f if not (a>=c and b>=d)]
        lost=len(f)-len(left)
        if a<=best[0] and b<=best[1] and lost>=2:
            if left and not pa:pa=i
            if not left and not fu:fu=i
        f=left+[(a,b)]
        best=max(a,best[0]),max(b,best[1])
        if best==(3,3) and f==[(3,3)]:break
    return pa,fu

assert first(np.array([[0,2],[1,1],[3,0],[1,2]]))==(4,0)
assert first(np.array([[0,2],[2,1],[3,0],[1,2]]))==(0,0)
m=when>=1483228800
i=i[m]; when=when[m]; yy=y[m]
assert len(i)==1826 and np.all(i>=2) and np.all(dt[i]-dt[i-2]==2*DAY)
def grades(x,v,i):
    a=abs(np.diff(np.log(np.c_[x[i-1,-1],x[i]]),axis=1))
    w=abs(np.diff(np.log(np.c_[x[i-2,-1],x[i-1]]),axis=1))
    now=np.stack([a,v[i]],axis=2)
    prev=np.stack([w,v[i-1]],axis=2)
    bins=np.quantile(prev,[.25,.5,.75],axis=1).transpose(1,0,2)
    return (now[:,:,None,:]>=bins[:,None,:,:]).sum(axis=2)
g=grades(x,vv,i)
xf=x.copy();xf[i[-1]+1]*=17
assert np.array_equal(g,grades(xf,vv,i))
out=np.zeros((len(i),3),dtype=int)
for j,w in enumerate(g):
    out[j,:2]=first(w)
    out[j,2]=first(np.c_[w[:,0],w[(np.arange(24)*5)%24,1]])[0]
pa,fu,pe=out.T
P,F,E=pa>0,fu>0,pe>0
q=Path('daily39/private_predictions.npz')
assert sha256(q.read_bytes()).hexdigest()=='2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383'
with np.load(q) as z:
    assert np.array_equal(when,z['t']) and np.array_equal(yy,z['y'])
    d=(z['additive']>z['prior'])==yy
w=np.where(yy,.5/yy.sum(),.5/(~yy).sum())
print(json.dumps(dict(n=len(i),partial=int(P.sum()),integral=int(F.sum()),permuted=int(E.sum()),
    partial_both=int((P&E).sum()),moved=int((P&E&(pa!=pe)).sum()),
    median_partial=float(np.median(pa[P])) if P.any() else None,distinct_errors=int((~d&P&~E).sum()),
    errors=int((~d&P).sum()),base=float(sum(w*d)),perfect_bound=float(sum(w*(d|P)))),
    sort_keys=True))

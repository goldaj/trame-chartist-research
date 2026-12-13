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

assert np.all(i>=2) and np.all(dt[i]-dt[i-2]==2*DAY)
def scan(x,vv,i):
    a=np.sign(np.diff(np.c_[x[i-1,-1],x[i]],axis=1)).astype(int)
    b=np.sign(np.diff(np.c_[vv[i-1,-1],vv[i]],axis=1)).astype(int)
    tables=np.zeros((len(i),4),int); last=[np.zeros(len(i),int) for _ in range(2)]
    close=[np.zeros(len(i),int) for _ in range(2)]
    for j in range(24):
        k=2*(a[:,j]>0)+(b[:,j]>0)
        valid=(a[:,j]!=0)&(b[:,j]!=0)
        tables[np.arange(len(i)),k]+=valid
        aa,bb,cc,dd=tables.T
        det=aa*dd-bb*cc
        sign=np.sign(det)
        for ii,state in enumerate((sign,np.where(abs(det)>tables.sum(1),sign,0))):
            hit=(state*last[ii]<0)&(close[ii]==0)
            close[ii][hit]=j+1
            r=state!=0;last[ii][r]=state[r]
    return np.c_[*close,abs(det)>tables.sum(1),tables.sum(1)]
z=scan(x,vv,i)
xf=x.copy();vf=vv.copy()
xf[i[-1]+1]*=17;vf[i[-1]+1]*=23
assert np.array_equal(z,scan(xf,vf,i))
assert ((z[:,1]==0)|((z[:,1]>=15)&(z[:,0]>0))).all()
pool=Path('daily39/private_predictions.npz')
assert sha256(pool.read_bytes()).hexdigest()=='2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383'
with np.load(pool) as n:t,label,f,prior=[n[k].ravel() for k in ('t','y','additive','prior')]
assert len(t)==1826 and t.max()<cut
ev=when>=int(np.datetime64('2017-01-01','s').astype(int))
assert np.array_equal(when[ev],t) and np.array_equal(y[ev],label)
train=(when>=int(np.datetime64('2013-01-01','s').astype(int)))&(when<t.min()-20*DAY)
label=label.astype(bool);correct=(f>prior)==label
w=np.where(label,.5/label.sum(),.5/(~label).sum())
assert round(100*float(w@correct),3)==54.521
out={'n':len(t),'train':int(train.sum()),'median_nonzero_pairs':float(np.median(z[ev,3]))}
for j,tag in enumerate(('simple','certified','terminal_certified')):
    m=z[ev,j]>0
    e=m&~correct
    out[tag]={'train':int((train&(z[:,j]>0)).sum()),'monitor':int(m.sum()),
        'per_year_origins':[int((m&((t-DAY).astype('datetime64[s]').astype('datetime64[Y]').astype(int)+1970==k)).sum()) for k in range(2016,2022)],
        'err0':int((e&~label).sum()),'err1':int((e&label).sum()),'ceiling_pct':100*float(w@(correct|m)),
        'median_hour':float(np.median(z[ev,j][m])) if j<2 and m.any() else None}
print(json.dumps(out,indent=2))

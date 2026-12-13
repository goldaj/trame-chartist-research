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
def scan(x,vv):
    i=np.arange(len(x))
    a=np.sign(np.diff(x,axis=1)).astype(int)
    b=np.sign(np.diff(vv,axis=1)).astype(int)
    tables=np.zeros((len(i),4),int); last=[np.zeros(len(i),int) for _ in range(2)]
    close=[np.zeros(len(i),int) for _ in range(2)]
    for j in range(x.shape[1]-1):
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

H=3600
ht=np.array(t)+H; hc=np.array(c); hv=np.array(v)
assert (np.diff(ht)>0).all() and (hc>0).all() and (hv>=0).all()
def pull(ends,ht,hc,hv):
    want=ends[:,None]-np.arange(17,-1,-1)*H
    i=np.minimum(np.searchsorted(ht,want),len(ht)-1)
    return hc[i],hv[i],(ht[i]==want).all(1)
toy_t=np.arange(21)*H
ct,vt,ok=pull(np.array([17*H]),toy_t,toy_t+1,toy_t)
assert ok.all() and ct[0,-1]==17*H+1 and vt[0,0]==0
test_t=np.delete(toy_t,3)
assert not pull(np.array([17*H]),test_t,test_t,test_t)[2].any()
changed=np.where(toy_t>17*H,-1,toy_t+1)
assert np.array_equal(pull(np.array([17*H]),toy_t,changed,toy_t)[0],ct)
ref=Path('exotic54/private_predictions.npz')
assert sha256(ref.read_bytes()).hexdigest()=='ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546'
with np.load(ref) as z:t,y,f,prior=[z[k].ravel() for k in ('t','y','cut','prior')]
y=y.astype(bool);correct=(f>prior)==y
w=np.where(y,.5/y.sum(),.5/(~y).sum())
assert len(t)==43800 and t.max()<cut and round(100*float(w@correct),3)==55.714
def epoch(s):return int(np.datetime64(s,'s').astype(int))
train=ht[(ht>=epoch('2013-01-01'))&(ht<t.min()-20*H)]
def allscan(targets):
    a,b,ok=pull(targets-3*H,ht,hc,hv)
    val=scan(a,b)
    val[~ok]=0
    return val,ok
A,ka=allscan(train);B,kb=allscan(t)
assert np.all((B[:,1]==0)|((B[:,1]>=15)&(B[:,0]>0)))
out={'train':len(A),'train_ok':int(ka.sum()),'n':len(B),'monitor_ok':int(kb.sum())}
for j,k in enumerate(('simple','certified','terminal_certified')):
    m=B[:,j]>0;e=m&~correct
    out[k]=dict(train=int((A[:,j]>0).sum()),monitor=int(m.sum()),err0=int((e&~y).sum()),err1=int((e&y).sum()),
                ceiling_pct=100*float(w@(correct|m)),median_hour=float(np.median(B[m,j])) if m.any() and j<2 else None)
print(json.dumps(out,indent=2))

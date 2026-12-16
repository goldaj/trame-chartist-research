from decimal import Decimal
import csv, hashlib, io, json, pathlib, sys, zipfile
import numpy as np
root=pathlib.Path(sys.argv[1]); data=pathlib.Path(sys.argv[2])
def sha(f): return hashlib.sha256(f.read_bytes()).hexdigest()
M=['2020-01','2020-02','2020-03','2020-05','2020-06','2021-05','2021-06']
f=root/'exotic115/private_predictions.npz'
assert sha(f)=='a23dff167ae199fe2df35e3f299819528f3eeed1ac97d9f0abc71e3b6bd81d01'
with np.load(f,allow_pickle=False) as z:t,y,q,p=[z[k] for k in ('t','y','cut','prior')]
y=y.astype(bool); assert len(t)==43800 and np.max(t)<1640995200 and np.all(t%3600==0)
archives={}; streams={};missing=[]
def ts(x):return int(np.datetime64(x,'s').astype(int))
for venue in ('spot','futures-um'):
    stream={}
    for month in M:
        archive=f'BTCUSDT-1h-{month}.zip'; f=data/f'{venue}-{archive}'
        if not f.exists():
            missing.append(f'{venue}:{month}'); continue
        hash=sha(f);assert hash==(f.parent/(f.name+'.CHECKSUM')).read_text().split()[0]
        with zipfile.ZipFile(f) as z:
            assert len(z.namelist())==1 and z.namelist()[0]==archive[:-4]+'.csv'
            with z.open(z.namelist()[0]) as src:
                rows=csv.reader(io.TextIOWrapper(src)); last=None; count=0; gaps=0; bad_ends=0
                for j,r in enumerate(rows):
                    if j==0 and r[0]=='open_time':continue
                    assert len(r)==12
                    o,c=int(r[0]),int(r[6]); assert o%3600000==0 and str(np.datetime64(o//1000,'s'))[:7]==month
                    assert last is None or o>last
                    if last is not None:gaps+=(o-last)//3600000-1
                    last=o; count+=1
                    if c!=o+3599999:
                        bad_ends+=1
                        continue
                    v,b=map(Decimal,(r[5],r[9]));n=int(r[8]);assert v.is_finite() and b.is_finite() and v>=0 and b>=0 and n>=0 and b<=v+Decimal('0.0000001')
                    if v>0:stream[o//1000]=(np.log1p(float(v)),np.log1p(n),float(2*min(b,v)/v-1))
        archives[f'{venue}:{month}']={'sha256':hash,'rows':count,'internal_gaps':gaps,'excluded_non_hour_ends':bad_ends}
    streams[venue]=stream

o=t-3600
older=o-7200
assert np.all(older+3600<=o-60)
X=np.zeros((len(t),10));ok=np.zeros(len(t),bool);calmonth=np.array([str(np.datetime64(int(z),'s'))[:7] for z in o])
mtrain=np.isin(calmonth,M[:3]);mtest=np.isin(calmonth,M[3:])
s=streams['spot'];f=streams['futures-um']
for i,k in enumerate(older):
    if not (mtrain[i] or mtest[i]):continue
    h=[k-7200,k-3600,k]
    if not all(u in s and u in f for u in h):continue
    a,b=s[k],f[k]
    E=np.array([f[u][2]-s[u][2] for u in h]); z=np.sign(E)
    end=(z[2]-z[1]) if z[0]==z[1] and z[1]!=0 else 0
    rev=(z[0]-z[1]) if z[2]==z[1] and z[1]!=0 else 0
    X[i]=[a[0],a[1],b[0],b[1],a[2],b[2],np.median(E),z.sum(),end,rev]
    ok[i]=True
tr=ok&mtrain; score=ok&mtest
assert len(set(calmonth[tr]))>=2 and len(set(calmonth[score]))>=2 and np.any(score&(o<ts('2021'))) and np.any(score&(o>=ts('2021')))
A=X[:,:4]; baseline=X[:,:6]; pers=X[:,:8]
def model(a):
    mu=a[tr].mean(0); sig=np.maximum(a[tr].std(0),1e-8)
    z=(a[tr]-mu)/sig
    beta=np.linalg.solve(z.T@z/len(z)+.1*np.eye(z.shape[1]),z.T@(y[tr].astype(float)-q[tr])/len(z))
    out=q.copy();out[score]=np.clip(q[score]+.25*((a[score]-mu)/sig)@beta,0,1)
    return out
arms={'cut':q,'activity':model(A),'current_level':model(baseline),'persistence':model(pers),'ending_toggle':model(X[:,:9]),'reversed_toggle':model(np.c_[pers,X[:,9]])}
out={'train_common':int(tr.sum()),'monitor_common':int(score.sum()),'train_scheduled':int(mtrain.sum()),'monitor_scheduled':int(mtest.sum()),'archives':archives,'missing':missing,'arms':{}}
ref=q>=p
for name,x in arms.items():
    pred=x>=p; used={}
    for key,m in [('pooled',score),('2020',score&(o<ts('2021'))),('2021',score&(o>=ts('2021')))]:
      z=y[m];h=pred[m]==z
      used[key]={'n':int(m.sum()),'repairs':int((m&(pred==y)&(ref!=y)).sum()),'harms':int((m&(pred!=y)&(ref==y)).sum()),'ba':float((h[z].mean()+h[~z].mean())/2),'brier':float(np.mean((x[m]-z)**2))}
    out['arms'][name]=used
print(json.dumps(out,indent=2,sort_keys=True))

from pathlib import Path
import numpy as np
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler
import csv,io,zipfile,hashlib,sys,json
root=Path(sys.argv[1]); H=3600;D=24*H
START=1577836800; MID=1593561600; END=1609459200
pins={}; bars={}; rejects=0
for m in range(1,13):
    p=root/f'ETHUSDT-1h-2020-{m:02}.zip';b=p.read_bytes()
    h,n=Path(str(p)+'.CHECKSUM').read_text().split();assert n.lstrip('*')==p.name and hashlib.sha256(b).hexdigest()==h
    pins[p.name]=h
    with zipfile.ZipFile(io.BytesIO(b)) as z:
        names=[s for s in z.namelist() if s.endswith('.csv')];assert len(names)==1
        for q in csv.reader(io.StringIO(z.read(names[0]).decode())):
            if q[0].lower() in ('opentime','open_time'):continue
            a,c=int(q[0]),int(q[6])
            if a%(H*1000) or c!=a+H*1000-1:
                rejects+=1;continue
            t=(c+1)//1000
            assert START<t<=END and t not in bars
            op,cl=float(q[1]),float(q[4])
            assert op>0 and cl>0
            bars[t]=(op,cl)
def x(t,book):
    tt=t-H*np.arange(24,0,-1)
    assert t%D==0 and tt[-1]==t-H
    if not all(int(j) in book for j in tt):return None
    rr=np.log(np.asarray([book[int(j)] for j in tt]))
    r=rr[:,1]-rr[:,0]
    net=r.sum()
    base=np.array([net,np.abs(r).sum(),r[12:].sum()])
    def duel(bb):
        d=bb-r[:12];p=(d>0).sum();m=(d<0).sum()
        o=int(p>=8 and net<0)-int(m>=8 and net>0)
        return np.r_[base,(p-m)/12,o]
    return np.r_[base,duel(r[12:]),duel(np.roll(r[12:],5))]
start=next(t for t in range(START+D,END,D) if x(t,bars) is not None)
assert np.array_equal(x(start,bars),x(start,{**bars,start:(3e-4,9e3),start+H:(14,58)}))
obs=[];X=[];Y=[]
for t in range(START,END-D,D):
    r=x(t,bars)
    if r is None or t not in bars or t+D not in bars:continue
    X.append(r);Y.append(bars[t+D][1]>bars[t][1]);obs.append(t)
X=np.asarray(X);y=np.asarray(Y);o=np.asarray(obs)
tr=(o+D<MID);te=o>=MID
assert sum(tr)>150 and sum(te)>150 and max(o[tr])+D<min(o[te])
pred={}
for k,z in [('base',X[:,:3]),('duel',X[:,3:8]),('rotation',X[:,8:13])]:
    sc=StandardScaler().fit(z[tr])
    lr=LogisticRegression(C=.1,max_iter=500,tol=1e-10,class_weight='balanced').fit(sc.transform(z[tr]),y[tr])
    pred[k]=lr.predict_proba(sc.transform(z[te]))[:,1]
pred['persistence']=np.where(X[te,0]>0,.75,.25)
pred['prevalence']=np.repeat(y[tr].mean(),int(sum(te)))
Y=y[te]; obs=o[te]
hit=(pred['base']>.5)==Y
_,g=np.unique((obs+3*D)//(7*D),return_inverse=True)
den=np.stack([np.bincount(g,weights=Y),np.bincount(g,weights=~Y)],axis=1)
rng=np.random.default_rng(20261215)
ix=rng.integers(len(den),size=(2000,len(den)));ds=den[ix].sum(1)
ix,ds=ix[(ds>0).all(1)],ds[(ds>0).all(1)]
R={}
for k,p in pred.items():
    c=(p>.5)==Y
    d=c.astype(int)-hit.astype(int)
    num=np.stack([np.bincount(g,weights=d*Y),np.bincount(g,weights=d*~Y)],axis=1)
    R[k]=dict(ba=float((c[Y].mean()+c[~Y].mean())/2),brier=float(np.mean((p-Y)**2)),
        fix=int(sum(d==1)),harm=int(sum(d==-1)),
        pp95=(100*np.quantile((num[ix].sum(1)/ds).mean(1),[.025,.975])).tolist())
print(json.dumps(dict(train=int(sum(tr)),monitor=int(sum(te)),hour_count=len(bars),noncanonical_rejected=rejects,
    positive_train=int(sum(y&tr)),positive_monitor=int(sum(y&te)),weeks=len(den),scores=R,source_sha256=pins),indent=2))

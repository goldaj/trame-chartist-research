import sys,csv,io,json,hashlib,zipfile
from pathlib import Path
import numpy as np
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
H=3600;END=1640995200;MID=1609459200
pin={};rejected={}
def read(root,s):
    out={}
    for y,m in [(2020,k) for k in range(9,13)]+[(2021,k) for k in range(1,13)]:
        f=root/f'{s}-1h-{y}-{m:02}.zip';b=f.read_bytes()
        ch=Path(str(f)+'.CHECKSUM').read_text().split()[0].lower()
        assert hashlib.sha256(b).hexdigest()==ch
        pin[f.name]=ch
        with zipfile.ZipFile(io.BytesIO(b)) as z:
            names=[k for k in z.namelist() if k.endswith('.csv')];assert len(names)==1
            for q in csv.reader(io.StringIO(z.read(names[0]).decode())):
                if not q[0].isdigit():continue
                a,c=int(q[0]),int(q[6]);assert a<1000*END
                if a%(H*1000) or c!=a+1000*H-1:
                    rejected[s,y]=rejected.get((s,y),0)+1;continue
                t=(c+1)//1000
                if t>=END:continue
                o,cl,hi,lo=map(float,(q[1],q[4],q[2],q[3]))
                assert t not in out and 0<lo<=min(o,cl)<=max(o,cl)<=hi
                out[t]=(cl,np.log(cl/o),np.log(hi/lo))
    return out
def token(t,P):
    k=list(range(t-7*H,t,H))
    assert k[-1]==t-H
    if not all(j in P for j in k):return None
    x=np.array([P[j][0] for j in k])
    def f(z):
        d=np.diff(np.log(z));return [d[-1],sum(d[-3:]),sum(d),np.std(d)]
    return np.r_[f(x),f(np.floor(x+.5))]
z={k*H:(1800+2.*k,0.,0.) for k in range(1,8)};q=8*H
v=token(q,z);np.testing.assert_equal(v[:4],v[4:])
np.testing.assert_equal(v,token(q,{**z,q:(9999.,0.,0.)}))
assert token(q,{k:v for k,v in z.items() if k!=5*H}) is None
P=read(Path(sys.argv[1]),'PAXGUSDT')
T=[];XX=[];Y=[];Q=[];alltest=0;ties=0
for t in sorted(P):
    if t+H not in P:continue
    if t>=MID:alltest+=1
    v=token(t,P)
    if v is None:continue
    if t>=MID and P[t+H][0]==P[t][0]:ties+=1
    T.append(t);XX.append(v);Y.append(P[t+H][0]>P[t][0]);Q.append(np.floor(P[t+H][0]+.5)>np.floor(P[t][0]+.5))
t=np.array(T);y=np.array(Y);ys=np.array(Q);X=np.stack(XX);tr=t+H<MID
assert max(t)+H<END
arms={'constant':np.full(len(t),.5)}
for n,k,u in [('paxg',range(4),y),('rounded_x',range(4,8),y),('rounded_y',range(4),ys),('rounded_both',range(4,8),ys)]:
    v=X[:,k];sc=StandardScaler().fit(v[tr])
    model=LogisticRegression(C=.1,max_iter=500,tol=1e-10,class_weight='balanced').fit(sc.transform(v[tr]),u[tr])
    arms[n]=model.predict_proba(sc.transform(v))[:,1]
out=dict(n_train=int(sum(tr)),train_labels_changed=int(sum(tr&(y!=ys))),n_test_native_all=alltest,exact_ties_test=ties,source_pins=pin,rejected={f'{a}-{b}':v for (a,b),v in rejected.items()},parts={})
cut=int(np.datetime64('2021-08-26T06:00:00','s').astype(int))
for a,sel in [('year',t>=MID),('pre',(t>=MID)&(t+H<=cut)),('post',(t>=MID)&(t-7*H>=cut))]:
    Y=y[sel];hit0=(arms['paxg'][sel]>.5)==Y
    _,g=np.unique((t[sel]+3*24*H)//(7*24*H),return_inverse=True)
    den=np.stack([np.bincount(g,weights=Y),np.bincount(g,weights=~Y)],axis=1)
    ix=np.random.default_rng(20261215).integers(len(den),size=(2000,len(den)));ds=den[ix].sum(1)
    ix,ds=ix[(ds>0).all(1)],ds[(ds>0).all(1)]
    R={}
    for n,p in arms.items():
        w=p[sel];hit=(w>.5)==Y;diff=hit.astype(int)-hit0.astype(int)
        num=np.stack([np.bincount(g,weights=diff*Y),np.bincount(g,weights=diff*~Y)],axis=1)
        R[n]=dict(ba=float((hit[Y].mean()+hit[~Y].mean())/2),brier=float(np.square(w-Y).mean()),fix=int(sum(diff==1)),harm=int(sum(diff==-1)),
                ci_pp=(100*np.quantile((num[ix].sum(1)/ds).mean(1),[.025,.975])).tolist())
    out['parts'][a]=dict(n=len(Y),arms=R)
print(json.dumps(out,indent=2))


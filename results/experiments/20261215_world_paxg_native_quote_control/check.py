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
def token(t,P,B,U):
    A=list(range(t-6*H,t,H));L=[k-6*H for k in A]
    assert A[-1]==t-H
    if not all(k in P for k in A) or not all(k in B and k in U for k in A+L):return None
    get=lambda X,dates:np.array([X[k][1] for k in dates])
    p=get(P,A);b=get(B,A);u=get(U,A);bl=get(B,L);ul=get(U,L)
    rel=lambda u,v: [u[-1]*v[-1],sum(u)*sum(v)]
    return np.r_[p[-1],sum(p[-3:]),sum(p),P[A[-1]][2],u[-1],sum(u),b[-1],sum(b),rel(p-u,b-u),rel(p-u,bl-ul)]
z={k*H:(1,((-1)**k)*.002,.01) for k in range(1,13)}; t0=13*H
np.testing.assert_equal(token(t0,z,z,z),token(t0,z,{**z,t0:(10,199,100)},z))
assert token(t0,z,{k:v for k,v in z.items() if k!=5*H},z) is None
roots=list(map(Path,sys.argv[1:4]))
P,B,U=(read(d,s) for d,s in zip(roots,('PAXGUSDT','BTCUSDT','USDCUSDT')))
T=[];XX=[];Y=[];alltest=0;ties=0
for t in sorted(P):
    if t+H not in P:continue
    if t>=MID:alltest+=1
    v=token(t,P,B,U)
    if v is None:continue
    if t>=MID and P[t+H][0]==P[t][0]:ties+=1
    T.append(t);XX.append(v);Y.append(P[t+H][0]>P[t][0])
t=np.array(T);y=np.array(Y);X=np.stack(XX);tr=t+H<MID
assert max(t)+H<END
arms={'constant':np.full(len(t),.5)}
for n,k in [('paxg',range(4)),('plus_usdc',range(6)),('plus_btc',range(8)),('relation',range(10)),('lag',(*range(8),10,11))]:
    v=X[:,k];sc=StandardScaler().fit(v[tr])
    model=LogisticRegression(C=.1,max_iter=500,tol=1e-10,class_weight='balanced').fit(sc.transform(v[tr]),y[tr])
    arms[n]=model.predict_proba(sc.transform(v))[:,1]
out=dict(n_train=int(sum(tr)),n_test_native_all=alltest,exact_ties_test=ties,source_pins=pin,rejected={f'{a}-{b}':v for (a,b),v in rejected.items()},parts={})
for a,b in [(1609459200,1625097600),(1625097600,1640995200)]:
    sel=(t>=a)&(t<b);Y=y[sel];hit0=(arms['paxg'][sel]>.5)==Y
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

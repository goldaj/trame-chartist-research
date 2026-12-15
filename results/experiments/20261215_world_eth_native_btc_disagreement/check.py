import sys,json,io,csv,hashlib,zipfile
from bisect import bisect_right
from pathlib import Path
import numpy as np
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
H=3600;END=1640995200;MID=1609459200
pins={};rejected={}
def read(roots,prefix,spot,asset="ETH"):
    out={}
    for y in (2020,2021):
        for m in range(1,13):
            name=f'{asset}USDT-{prefix}-{y}-{m:02}.zip'
            f=next(d/name for d in roots if (d/name).is_file())
            data=f.read_bytes();pin=Path(str(f)+'.CHECKSUM').read_text().split()[0].lower()
            assert hashlib.sha256(data).hexdigest()==pin
            pins[name]=pin
            with zipfile.ZipFile(io.BytesIO(data)) as z:
                file=[n for n in z.namelist() if n.endswith('.csv')];assert len(file)==1
                for q in csv.reader(io.StringIO(z.read(file[0]).decode())):
                    if not q[0].isdigit():continue
                    a=int(q[0]);assert a<END*1000
                    if spot:
                        if int(q[6])!=a+3600000-1 or a%3600000:
                            rejected[y]=rejected.get(y,0)+1;continue
                        k=a//1000+H
                        if k>=END:continue
                        o,c=float(q[1]),float(q[4])
                        v=(c,np.log(c/o))
                    else:
                        k=a # ms
                        v=(int(q[1]),float(q[2]))
                    assert k not in out
                    out[k]=v
    return out
def tokens(t,S,B):
    k=list(range(t-6*H,t,H))
    assert k[-1]==t-H
    if not all(j in S and j in B and j-24*H in B for j in k):return None
    e=np.array([S[j][1] for j in k]);b=np.array([B[j][1] for j in k]);l=np.array([B[j-24*H][1] for j in k])
    def f(a):return [*(e-a)[-3:],sum(np.sign(e)!=np.sign(a))]
    return [*e[-3:],sum(e),*b[-3:],sum(b),*f(b),*f(l)]
z={i*H:(1.,(-1)**i*.01) for i in range(1,31)};q=31*H
assert tokens(q,z,z)==tokens(q,z,{**z,q:(1.,100)})
assert tokens(q,z,{j:v for j,v in z.items() if j!=q-H}) is None
*spot,btc=map(Path,sys.argv[1:])
S=read(spot,'1h',True);B=read([btc],'1h',True,asset='BTC')
tt=[];xx=[];yy=[]
all_test=sum(t+H in S for t in S if MID<=t<END-H)
for t in sorted(S):
    x=tokens(t,S,B)
    if x is None or t+H not in S:continue
    tt.append(t);xx.append(x);yy.append(S[t+H][0]>S[t][0])
t=np.array(tt);X=np.array(xx);y=np.array(yy);tr=t+H<MID
assert max(t)+H<END
P={}
for name,cols in [('price',range(4)),('btc',range(8)),('disagree',[*range(4),*range(8,12)]),('lag',[*range(4),*range(12,16)])]:
    Z=X[:,cols];sc=StandardScaler().fit(Z[tr]);model=LogisticRegression(C=.1,max_iter=500,tol=1e-10,class_weight='balanced')
    model.fit(sc.transform(Z[tr]),y[tr]);P[name]=model.predict_proba(sc.transform(Z))[:,1]
out=dict(train=int(sum(tr)),test_target_support_before_joint_eligibility=all_test,archives=pins,rejected=rejected,parts={})
for a,b in [(1609459200,1625097600),(1625097600,1640995200)]:
    sel=(t>=a)&(t<b);Y=y[sel];hit0=(P['price'][sel]>.5)==Y
    _,g=np.unique((t[sel]+3*24*H)//(7*24*H),return_inverse=True)
    den=np.stack([np.bincount(g,weights=Y),np.bincount(g,weights=~Y)],axis=1)
    ix=np.random.default_rng(20261215).integers(len(den),size=(2000,len(den)));ds=den[ix].sum(1)
    ix,ds=ix[(ds>0).all(1)],ds[(ds>0).all(1)]
    R={}
    for name,p in P.items():
        w=p[sel];hit=(w>.5)==Y;diff=hit.astype(int)-hit0.astype(int)
        num=np.stack([np.bincount(g,weights=diff*Y),np.bincount(g,weights=diff*~Y)],axis=1)
        R[name]=dict(ba=float((hit[Y].mean()+hit[~Y].mean())/2),brier=float(np.square(w-Y).mean()),fix=int(sum(diff==1)),harm=int(sum(diff==-1)),
                ci_pp=(100*np.quantile((num[ix].sum(1)/ds).mean(1),[.025,.975])).tolist())
    out['parts'][a]=dict(n=len(Y),arms=R)
print(json.dumps(out,indent=2))


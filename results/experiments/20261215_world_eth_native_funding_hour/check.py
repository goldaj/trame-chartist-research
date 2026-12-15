import sys,json,io,csv,hashlib,zipfile
from bisect import bisect_right
from pathlib import Path
import numpy as np
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
H=3600;END=1640995200;MID=1609459200
pins={};rejected={}
def read(roots,prefix,spot):
    out={}
    for y in (2020,2021):
        for m in range(1,13):
            name=f'ETHUSDT-{prefix}-{y}-{m:02}.zip'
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
def event(o,ft,F):
    i=bisect_right(ft,1000*(o-H))-1
    if i<3:return None
    age=o-ft[i]/1000
    if not 1<=age/H<=9:return None
    recent=ft[i-3:i+1]
    if any(F[q][0]!=8 for q in recent) or not all(7.5<=(r-l)/(1000*H)<=8.5 for l,r in zip(recent,recent[1:])):return None
    _,a=F[recent[-1]];_,b=F[recent[-2]];_,c=F[recent[-3]]
    return age/H,a,a-b,b,b-c
T=[i*8*H*1000 for i in range(5)];R={k:(8,i*.001) for i,k in enumerate(T)}
oo=33*H
assert event(oo,T,R)[1]==.004
assert event(oo-1,T,R)[1]==.003
assert event(oo,T+[T[-1]+1],{**R,T[-1]+1:(8,-1)})==event(oo,T,R)
*spot,fr=map(Path,sys.argv[1:])
S=read(spot,'1h',True);F=read([fr],'fundingRate',False);ft=sorted(F)
tt=[];xx=[];yy=[]
all_test=sum(t+H in S for t in S if MID<=t<END-H)
for t in sorted(S):
    ev=event(t,ft,F)
    if ev is None or t+H not in S:continue
    kk=list(range(t-6*H,t,H))
    if not all(k in S for k in kk):continue
    assert kk[-1]==t-H
    w=[S[k][1] for k in kk]
    tt.append(t);xx.append([*w[-3:],sum(w),*ev]);yy.append(S[t+H][0]>S[t][0])
t=np.array(tt);X=np.array(xx);y=np.array(yy);tr=t+H<MID
assert max(t)+H<END
P={}
for name,cols in [('price',range(4)),('age',range(5)),('funding',range(7)),('lag',[*range(5),7,8])]:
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

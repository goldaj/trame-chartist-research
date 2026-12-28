"""Shared asset-relative grammar. Six input directories as in the world-leadership pilot."""
import os
for k in ("OPENBLAS_NUM_THREADS","OMP_NUM_THREADS","MKL_NUM_THREADS"):os.environ[k]="1"
import numpy as np
import datetime as dt, json, calendar, hashlib, sys, math
from pathlib import Path
from fractions import Fraction
from itertools import product,combinations
HASHES=[
["bbbdafc4ed9c907508658897f0a8952d5a0ded98b2d6b5acd8b79ba49db981fe","ab042e9d8c852655ec208635db78b672100a3f78df446b8f7de083bac519d9ef","edaff15361d551c68b0d8b2cea1c60aff6605579378dab01f6456ded3a3c1cee","ff873b907b8c4d0866bbef1d04482c42eb9f1b55ee03a40b7bb642bca59bbafd"],
["2aa1f38e2566710a5e97f59df331fd7b1f00d55f59c422cc933b274abe3261e4","f4ada6dd9ca7b847d8b04ce91bb732572aef10b8bd14974fd3264ca7622488f2","08e90be96bc438f634979f93f6276078189d080108ab60b11a75519d65cb7014","7fd57a7236dda65f3d269c718cccd1158f97e48cf2b05efa5468e3c4aa77460c"],
["949b87768ec6823974f9eb16620488af3ecf25da7cf162ddf44db45ce0acb8b8","2dfe2c5fe5d91fce673348b5aba060e7c98749866103ab199003ca9c969cc6a2","a755baeda64476820f8197e69e46f7990bdda4008a48adbc825ac448305dbe56","ddb9fbfea386da265e129537ff7a6f9449321ac9e0a30dae44d2bde49569ffab"],
["e303e15323f565abdec36a3fed076f48fdb878e30498360d81b31a06f5d3f011","00f6e86a6daec6e3677dc9d2a682f9dbbf644615b71e16551bf431c4d6510c38","ce5bcd7e1f80b2dbc7567999f099527734331ea5995601e66899a89e43f28166","92c38c83d7b7cab7a5ef95d1efaa606298165d5192efdfc642e52782b570a951"]]
def read(roots):
    ts=[];vals=[];trim=[]
    for i,coin in enumerate(["BTC","ETH","XRP","LTC"]):
        days=[];v=[]
        for j,y in enumerate(range(2018,2022)):
            d=roots[2*i+(j>=2)] if i<2 else roots[i+2]
            raw=(Path(d)/f"{y}.json").read_bytes()
            assert hashlib.sha256(raw).hexdigest()==HASHES[i][j],(coin,y)
            a=json.loads(raw)["data"];assert a["pair"]==coin+"/USD"
            start=int(dt.datetime(y,1,1,tzinfo=dt.timezone.utc).timestamp());n=365+calendar.isleap(y);end=start+n*86400
            z=a["ohlc"];keep=[r for r in z if start<=int(r["timestamp"])<end];trim.append({"asset":coin,"year":y,"outside":len(z)-len(keep)})
            assert len(keep)==n
            for k,row in enumerate(keep):
                t=int(row["timestamp"]);assert t==start+k*86400
                o,h,l,c,vol=[float(row[k]) for k in ("open","high","low","close","volume")];assert 0<l<=min(o,c)<=max(o,c)<=h and vol>=0 and all(map(math.isfinite,(o,h,l,c,vol)))
                days.append(t);v.append([Fraction(row['close']),Fraction(row['high']),Fraction(row['low']),Fraction(row['open'])])
        if i==0:ts=days
        else:assert ts==days
        vals.append(v)
    return np.array(ts),np.array(vals,dtype=object),trim


def fit(x,y,k):
    f=np.stack([np.bincount(x[y==a],minlength=k)+4/k for a in range(2)]);f/=f.sum(axis=1,keepdims=True)
    return f[1]/(f[0]+f[1])




def sign(x):return int(x>0)-int(x<0)
def content(w):
    p=a=0
    for v in w:p+=v;a+=p
    q=sorted(w);n=len(w);md=q[n//2] if n%2 else q[n//2-1]+q[n//2]
    return sign(p),sign(md),sign(2*a-(n+1)*p)
def parse(seq,policy,schedule=None):
    w=[];lastlen=token=emissions=triggers=0;mode=int(policy not in ("med","inverse"));out=[];events=[]
    for i,x in enumerate(seq):
        if policy=="delayed" and i==0:out.append((0,0,0,0,0,mode));continue
        oldmode=mode;w.append(x);n=len(w);p=content(w);trig=n>=3 and p[0]*p[2 if mode else 1]<0
        emit=n==4 if policy=="fixed" else bool(schedule[i-1]) if policy=="delayed" else n==8 or trig
        if emit:
            token=9*(p[0]+1)+3*(p[1]+1)+p[2]+1;lastlen=n;emissions+=1;triggers+=int(trig and policy not in ("fixed","delayed"));events.append((i,n));w=[];n=0
            if policy=="route":mode=int(p[1]==p[2])
            if policy=="inverse":mode=int(p[1]!=p[2])
            if policy=="alt":mode=1-mode
        else:assert oldmode==mode
        out.append((lastlen,token,n,emissions,triggers,mode))
    return out,events
def allm(w):
    a,e=parse(w,"route");b,f=parse(w,"inverse");c,_=parse(w,"alt");d,_=parse(w,"med");g,_=parse(w,"area");h,_=parse(w,"fixed");schedule=[0]*len(w)
    for i,n in e:schedule[i]=1
    k,z=parse(w,"delayed",schedule);assert z==[(i+1,n) for i,n in e if i+1<len(w)]
    return [a,b,c,d,g,h,k],len(z),e,f
def run(roots):
    fixtures=checks=distinct=0
    for A,n in [((-2,-1,0,1,2),5),((-4,-2,-1,0,1,2,4),4)]:
        for tup in product(A,repeat=n):
            a,_,e,f=allm(tup);mirror,*_=allm(tuple(-v for v in tup));distinct+=int([i for i,k in e]!=[i for i,k in f])
            for i in range(n):
                v,*_=allm(tup[:i+1])
                for j in range(7):
                    assert a[j][i]==v[j][-1] and a[j][i][0]==mirror[j][i][0] and a[j][i][5]==mirror[j][i][5]
                    assert not a[j][i][0] or a[j][i][1]+mirror[j][i][1]==26
                    checks+=1
            fixtures+=1
    ts,d,trim=read(roots);c=d[:,:,0];l=np.zeros((4,len(ts)),dtype=int);l[:,1:]=(c[:,1:]>c[:,:-1]).astype(int)
    S=np.zeros((4,7,len(ts),6),dtype=int);matched=0
    for i in range(4):
        r=c[i,1:]-c[i,:-1];a,z,*_=allm(r);matched+=z
        S[i,:,1:,:]=np.array(a)
    valid=np.array([t for t in range(34,len(ts)-1) if ts[t+1]-ts[t-34]==35*86400]);out=[]
    stamp=lambda y,m:int(dt.datetime(y,m,1,tzinfo=dt.timezone.utc).timestamp())
    for lo,hi in [(2019,2020),(2020,2022)]:
        tr=valid[ts[valid+1]<stamp(lo,1)];te=valid[(ts[valid+1]>=stamp(lo,1))&(ts[valid+1]<stamp(hi,1))]
        edges=np.r_[0,np.flatnonzero(np.diff(ts[te+1])!=86400)+1,len(te)];rng=np.random.default_rng(20261228+lo);parts=[]
        for b,q in zip(edges[:-1],edges[1:]):
            n=q-b;a=(rng.integers(0,n,(1000,math.ceil(n/30),1))+np.arange(30)[None,None,:])%n;parts.append(b+a.reshape(1000,-1)[:,:n])
        ix=np.concatenate(parts,axis=1)
        for g,asset in enumerate(["BTC","ETH","XRP","LTC"]):
            peers=[i for i in range(4) if i!=g];own=l[g];cnt=4*own+l[peers].sum(axis=0);y=own[te+1];yt=own[tr+1]



            a,b,alt,med,area,f,d0=[S[peers,j] for j in range(7)]
            def vote(z):return (z[:,:,1]//9-1).sum(axis=0)
            net,inv,al,mv,av,fix,delay=map(vote,(a,b,alt,med,area,f,d0))
            mode=a[:,:,5].sum(axis=0);fresh=(a[:,:,2]==0).sum(axis=0);length=np.sign((a[:,:,0]-6).sum(axis=0)).astype(int)
            lag=np.roll(net,1)
            keys=[own,cnt]+[7*cnt+v+3 for v in (net,inv,al,mv,av,fix,delay,lag)]+[4*cnt+mode,3*cnt+length+1,28*cnt+4*(net+3)+mode,4*cnt+fresh]
            names=["LAST","COUNT","ROUTE","INVERSE","ALT","ALWAYS-MED","ALWAYS-AREA","FIX4","CLOCK-LAG","TOKEN-LAG","MODE","LENGTH","JOINT","FRESH"];sizes=[2,8]+[56]*8+[32,24,224,32]
            probs=np.array([fit(x[tr],yt,s)[x[te]] for x,s in zip(keys,sizes)]);dec=probs>.5
            def ba(a):return float((a[y==0].mean()+a[y==1].mean())/2)
            def cmp(a,b):
                diff=(a==y).astype(int)-(b==y).astype(int);yy=y[ix];dd=diff[ix];nn0=(yy==0).sum(axis=1);nn1=(yy==1).sum(axis=1);ok=(nn0>0)&(nn1>0);bb=.5*((dd*(yy==0)).sum(axis=1)[ok]/nn0[ok]+(dd*(yy==1)).sum(axis=1)[ok]/nn1[ok])
                return dict(delta=ba(diff),raw_delta=float(diff.mean()),lower=float(np.sort(bb)[int(.05*len(bb))]),repairs=[int(((diff==1)&(y==k)).sum()) for k in (0,1)],harms=[int(((diff==-1)&(y==k)).sum()) for k in (0,1)],flips=int((a!=b).sum()))


            result=[dict(name=n,ba=ba(dec[j]==y),raw=float((dec[j]==y).mean()),support=int(len(set(keys[j][tr]))),balanced_nll=ba(-np.log(np.where(y,probs[j],1-probs[j]))),vsLAST=cmp(dec[j],dec[0]),vsCOUNT=cmp(dec[j],dec[1]),vsROUTE=cmp(dec[j],dec[2]),vsINV=cmp(dec[j],dec[3]),vsALT=cmp(dec[j],dec[4]),vsMED=cmp(dec[j],dec[5]),vsAREA=cmp(dec[j],dec[6]),vsFIX=cmp(dec[j],dec[7]),vsCLOCK=cmp(dec[j],dec[8]),vsLAG=cmp(dec[j],dec[9])) for j,n in enumerate(names)]
            out.append(dict(asset=asset,lo=lo,hi=hi,train=len(tr),test=len(te),classes=[int((y==a).sum()) for a in (0,1)],closures=[int((z[:,te,2]==0).sum()) for z in (a,b,alt,med,area,f,d0)],vote_differences=[int((net[te]!=v[te]).sum()) for v in (inv,al,mv,av,fix,delay,lag)],results=result))
    return dict(fixtures=fixtures,checks=checks,distinct=distinct,exact_delay_pairs=matched,hashes=HASHES,trim=trim,windows=out)
if __name__=="__main__":print(json.dumps(run(sys.argv[1:]),sort_keys=True,indent=2))

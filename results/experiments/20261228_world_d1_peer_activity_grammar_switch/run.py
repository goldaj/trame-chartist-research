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
                days.append(t);v.append([Fraction(row['close']),Fraction(row['high']),Fraction(row['low']),Fraction(row['open']),Fraction(row['volume'])])
        if i==0:ts=days
        else:assert ts==days
        vals.append(v)
    return np.array(ts),np.array(vals,dtype=object),trim


def fit(x,y,k):
    f=np.stack([np.bincount(x[y==a],minlength=k)+4/k for a in range(2)]);f/=f.sum(axis=1,keepdims=True)
    return f[1]/(f[0]+f[1])




def high(x,h):
    assert len(h)==30
    q=sorted(h);return int(2*x>q[14]+q[15])
def sign(x):return int(x>0)-int(x<0)
def content(w):
    p=a=0
    for v in w:p+=v;a+=p
    q=sorted(w);n=len(w);md=q[n//2] if n%2 else q[n//2-1]+q[n//2]
    return sign(p),sign(md),sign(2*a-(n+1)*p)
def parse(r,sg,v,lag,own,policy,schedule=None):
    w=[];idx=[];mode=1;state=[];events=[];lastlen=token=0
    for i,x in enumerate(r):
        if policy=="delay" and i==0:state.append((0,0,mode,len(events)));continue
        old=mode;w.append(x);idx.append(i);n=len(w);p=content(w)
        close=n==4 if policy=="fixed" else bool(schedule[i-1]) if policy=="delay" else n==8 or (n>=3 and p[0]*p[2 if mode else 1]<0)
        if close:
            lastlen=n;token=9*(p[0]+1)+3*(p[1]+1)+p[2]+1;events.append((i,n));prev=mode
            if policy in ("peer","unit","lag","reverse","own"):
                if policy=="own":vote=sum(sign(r[j])*own[j] for j in idx)
                elif policy=="unit":vote=sum(sum(sg[j]) for j in idx)
                else:
                    weights=lag if policy=="lag" else v
                    order=idx[::-1] if policy=="reverse" else idx
                    vote=sum(sum(sg[j][k]*weights[z][k] for k in range(3)) for j,z in zip(idx,order))
                mode=int(sign(vote)==p[0])
            elif policy=="geom":mode=int(p[1]==p[2])
            w=[];idx=[]
        else:assert mode==old
        state.append((lastlen,token,mode,len(events)))
    return state,events
def allp(r,s,v,lag,own):
    names=["peer","unit","lag","reverse","own","geom","fixed"];a=[parse(r,s,v,lag,own,k) for k in names];schedule=[0]*len(r)
    for i,n in a[0][1]:schedule[i]=1
    a.append(parse(r,s,v,lag,own,"delay",schedule));assert a[-1][1]==[(i+1,n) for i,n in a[0][1] if i+1<len(r)]
    return a
def run(roots):
    fixtures=0;checks=0;distinct=0
    for r in product((-1,0,1),repeat=5):
        for s in ((1,-1,1),(-1,1,-1),(0,0,0)):
            sg=[s,tuple(-v for v in s),s,s,tuple(-v for v in s)]
            for h in (1,3):
                v=[(Fraction(1),Fraction(h),Fraction(2)) if j%2 else (Fraction(h),Fraction(1),Fraction(2)) for j in range(5)]
                lag=[(Fraction(1),)*3]+v[:-1];own=[Fraction(1),Fraction(2),Fraction(1),Fraction(3),Fraction(1)]
                a=allp(r,sg,v,lag,own);b=allp([3*x for x in r],sg,[[4*q for q in z] for z in v],[[4*q for q in z] for z in lag],[4*x for x in own]);assert a==b
                distinct+=int(a[0][0]!=a[1][0])
                for j in range(1,6):
                    p=allp(r[:j],sg[:j],v[:j],lag[:j],own[:j])
                    for k in range(8):assert p[k][0][-1]==a[k][0][j-1];checks+=1
                fixtures+=1
    # Distinguishing fixture: two positive peers outweighed by the third, on a closing AREA word.
    r=[-1,1,1,1,-1];sg=[(1,1,-1)]*5;v=[(Fraction(1),Fraction(1),Fraction(5))]*5;lag=v;own=[Fraction(1)]*5
    a=allp(r,sg,v,lag,own);assert a[0][0][2][2]==0 and a[1][0][2][2]==1
    distinct+=1;fixtures+=1
    for j in range(1,6):
        q=allp(r[:j],sg[:j],v[:j],lag[:j],own[:j])
        for k in range(8):assert q[k][0][-1]==a[k][0][j-1];checks+=1
    assert distinct>0
    ts,d,trim=read(roots);c=d[:,:,0];vol=d[:,:,4];l=np.zeros((4,len(ts)),dtype=int);l[:,1:]=(c[:,1:]>c[:,:-1]).astype(int)
    start=31;V=np.empty((4,len(ts)),dtype=object)
    for g in range(4):
        for t in range(30,len(ts)):
            q=sorted(vol[g,t-30:t]);m=(q[14]+q[15])/2;assert m>0;V[g,t]=vol[g,t]/m
    out=[];stamp=lambda y,m:int(dt.datetime(y,m,1,tzinfo=dt.timezone.utc).timestamp())
    valid=np.arange(start+19,len(ts)-1);assert np.all(np.diff(ts)==86400)
    for g,asset in enumerate(["BTC","ETH","XRP","LTC"]):
        peers=[i for i in range(4) if i!=g];own=l[g];cnt=4*own+l[peers].sum(axis=0)
        r=list(c[g,start:]-c[g,start-1:-1]);s=[[sign(c[i,t]-c[i,t-1]) for i in peers] for t in range(start,len(ts))];v=[[V[i,t] for i in peers] for t in range(start,len(ts))];lag=[[V[i,t-1] for i in peers] for t in range(start,len(ts))];ov=list(V[g,start:]);p=allp(r,s,v,lag,ov)
        # pad with dummy values, never fitted
        st=[np.array([(0,0,1,0)]*start+x[0],dtype=int) for x in p];assert all(np.all((x[valid,0]>=3)&(x[valid,0]<=8)) for x in st)
        def key(x):return 162*own+27*(x[:,0]-3)+x[:,1]
        keys=[own,cnt,2*own+st[0][:,2]]+[key(x) for x in st]+[162*own+27*(np.roll(st[0][:,0],1)-3)+np.roll(st[0][:,1],1)]
        names=["LAST","COUNT","MODE","PEER-ACTIVITY","PEER-UNIT","PEER-LAGVOL","PEER-REVERSE","OWN-ACTIVITY","GEOM","FIX4","CLOCK-LAG","TOKEN-LAG"];sizes=[2,8,4]+[324]*9
        for lo,hi in [(2019,2020),(2020,2022)]:
            tr=valid[ts[valid+1]<stamp(lo,1)];te=valid[(ts[valid+1]>=stamp(lo,1))&(ts[valid+1]<stamp(hi,1))]
            rng=np.random.default_rng(20261228+lo);n=len(te);ix=((rng.integers(0,n,(1000,math.ceil(n/30),1))+np.arange(30)[None,None,:])%n).reshape(1000,-1)[:,:n];y=own[te+1];yt=own[tr+1]
            probs=np.array([fit(k[tr],yt,s)[k[te]] for k,s in zip(keys,sizes)]);dec=probs>.5
            def ba(a):return float((a[y==0].mean()+a[y==1].mean())/2)
            def cmp(a,b):
                diff=(a==y).astype(int)-(b==y).astype(int);yy=y[ix];dd=diff[ix];nn0=(yy==0).sum(axis=1);nn1=(yy==1).sum(axis=1);ok=(nn0>0)&(nn1>0);bb=.5*((dd*(yy==0)).sum(axis=1)[ok]/nn0[ok]+(dd*(yy==1)).sum(axis=1)[ok]/nn1[ok])
                return dict(delta=ba(diff),raw_delta=float(diff.mean()),lower=float(np.sort(bb)[int(.05*len(bb))]),repairs=[int(((diff==1)&(y==k)).sum()) for k in (0,1)],harms=[int(((diff==-1)&(y==k)).sum()) for k in (0,1)],flips=int((a!=b).sum()))
            result=[dict(name=z,ba=ba(dec[j]==y),raw=float((dec[j]==y).mean()),support=int(len(set(keys[j][tr]))),balanced_nll=ba(-np.log(np.where(y,probs[j],1-probs[j]))),vsLAST=cmp(dec[j],dec[0]),vsCOUNT=cmp(dec[j],dec[1]),vsUNIT=cmp(dec[j],dec[4]),vsLAG=cmp(dec[j],dec[5]),vsREVERSE=cmp(dec[j],dec[6]),vsOWN=cmp(dec[j],dec[7]),vsCLOCK=cmp(dec[j],dec[10])) for j,z in enumerate(names)]
            out.append(dict(asset=asset,lo=lo,hi=hi,train=len(tr),test=len(te),classes=[int((y==a).sum()) for a in (0,1)],mode_area=int(st[0][te,2].sum()),code_differences=[int((keys[3][te]!=k[te]).sum()) for k in keys[4:]],exact_delay_pairs=len(p[-1][1]),results=result))
    return dict(fixtures=fixtures,checks=checks,distinct=distinct,hashes=HASHES,trim=trim,windows=out)
if __name__=="__main__":print(json.dumps(run(sys.argv[1:]),sort_keys=True,indent=2))

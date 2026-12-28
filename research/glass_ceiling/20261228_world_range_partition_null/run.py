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




def high(x,h):
    assert len(h)==30
    q=sorted(h);return int(2*x>q[14]+q[15])
from itertools import combinations
def expected_num(N,K,n,N0,N1):
    den=math.comb(N,K)
    return Fraction(sum(math.comb(n,k)*math.comb(N-n,K-k)*max(k*N0,(n-k)*N1) for k in range(max(0,K-(N-n)),min(K,n)+1)),den)
def run(roots):
    fixtures=0
    for N in range(1,9):
        for K in range(N+1):
            for n in range(N+1):
                vals=[]
                for p in combinations(range(N),K):
                    k=sum(i<n for i in p);vals.append(max(k*7,(n-k)*5))
                assert expected_num(N,K,n,7,5)==Fraction(sum(vals),len(vals));fixtures+=1
    ts,d,trim=read(roots);c=d[:,:,0];l=np.zeros((4,len(ts)),dtype=int);l[:,1:]=(c[:,1:]>c[:,:-1]).astype(int)
    # Ratio to preceding close, not price level; candle range is not tick path.
    R=(d[:,1:,1]-d[:,1:,2])/c[:,:-1];A=np.abs(c[:,1:]-c[:,:-1])/c[:,:-1];X=R-A
    ar=np.zeros((4,len(ts),3),dtype=int)
    for i in range(4):
        for t in range(31,len(ts)):
            for j,Z in enumerate((R,A,X)):
                ar[i,t,j]=high(Z[i,t-1],Z[i,t-31:t-1])
    valid=np.array([t for t in range(34,len(ts)-1) if ts[t+1]-ts[t-34]==35*86400]);out=[]
    stamp=lambda y,m:int(dt.datetime(y,m,1,tzinfo=dt.timezone.utc).timestamp())
    for lo,hi in [(2019,2020),(2020,2022)]:
        tr=valid[ts[valid+1]<stamp(lo,1)];te=valid[(ts[valid+1]>=stamp(lo,1))&(ts[valid+1]<stamp(hi,1))]
        for g,asset in enumerate(["BTC","ETH","XRP","LTC"]):
            peers=[i for i in range(4) if i!=g];own=l[g];cnt=4*own+l[peers].sum(axis=0);y=own[te+1];yt=own[tr+1]
            r,a,x=ar[peers].sum(axis=0).T;ownr,owna,ownx=ar[g].T
            lagr,laga,lagx=np.roll(r,1),np.roll(a,1),np.roll(x,1)
            # Equal alphabets for counts and delayed variants; own/peer joint uses same 8 cells in each.
            keys=[own,cnt,4*cnt+r,4*cnt+a,4*cnt+x,4*cnt+lagr,4*cnt+lagx,2*cnt+ownr,2*cnt+owna,8*cnt+2*r+ownr,8*cnt+2*x+ownx,8*cnt+2*lagx+ownx]
            names=["LAST","COUNT","PEER-RANGE","PEER-ABS","PEER-EXCESS","LAG-RANGE","LAG-EXCESS","OWN-RANGE","OWN-ABS","JOINT-RANGE","JOINT-EXCESS","JOINT-LAG-EXCESS"];sizes=[2,8,32,32,32,32,32,16,16,64,64,64]
            for split,ii in [("TRAIN",tr),("DEV",te)]:
                yy=own[ii+1];bas=cnt[ii];N0=int((yy==0).sum());N1=int((yy==1).sum());den=2*N0*N1
                base=sum(max(int(((bas==p)&(yy==1)).sum())*N0,int(((bas==p)&(yy==0)).sum())*N1) for p in set(bas))
                result=[]
                for j in range(1,len(keys)):
                    kk=keys[j][ii];actual=0;expect=Fraction(0);cells=0;tiny=0;single=0;maxcount=0
                    for p in set(bas):
                        sel=bas==p;N=int(sel.sum());K=int(yy[sel].sum())
                        for q in set(kk[sel]):
                            z=sel&(kk==q);n=int(z.sum());u=int(yy[z].sum());cells+=1;tiny+=int(n<=5);single+=int(n==1);maxcount=max(maxcount,n)
                            actual+=max(u*N0,(n-u)*N1);expect+=expected_num(N,K,n,N0,N1)
                    assert actual>=base and expect>=base
                    result.append(dict(name=names[j],oracle_ba=actual/den,null_mean_ba=float(expect/den),increment_pp=100*(actual-base)/den,null_increment_pp=100*float((expect-base)/den),excess_pp=100*float((actual-expect)/den),cells=cells,cells_le5=tiny,singletons=single,max_cell=maxcount))
                out.append(dict(asset=asset,lo=lo,hi=hi,split=split,n=len(ii),classes=[N0,N1],count_oracle=base/den,results=result))
    return dict(fixtures=fixtures,hashes=HASHES,trim=trim,windows=out)
if __name__=="__main__":print(json.dumps(run(sys.argv[1:]),sort_keys=True,indent=2))

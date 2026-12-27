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
                days.append(t);v.append([Fraction(row['close']),h,l,vol])
        if i==0:ts=days
        else:assert ts==days
        vals.append(v)
    return np.array(ts),np.array(vals,dtype=object),trim



def rank(a,g):return sum(x<a[g] for j,x in enumerate(a) if j!=g)
def run(roots):
    toy=list(map(Fraction,["1","1","2","3"]));assert [rank(toy,g) for g in range(4)]==[0,0,2,3] and [rank([x*2 for x in toy],g) for g in range(4)]==[0,0,2,3]
    ts,d,trim=read(roots);c=d[:,:,0];v=d[:,:,3];rs=[None]+[[c[g,t]/c[g,t-1] for g in range(4)] for t in range(1,len(ts))]
    data=[]
    for t in range(2,len(ts)-1):
        if np.min(v[:,t-2:t+1])<=0:continue
        a,b,z=rs[t],rs[t-1],rs[t+1];w=[[int(a[g]>1),rank(a,g),4*int(a[g]>1)+rank(a,g),4*int(a[g]>1)+rank(b,g)] for g in range(4)];data.append((dt.datetime.fromtimestamp(ts[t+1],tz=dt.timezone.utc).year,w,[int(z[g]>1) for g in range(4)]))
    Y=np.array([r[2] for r in data]);X=np.array([r[1] for r in data]);yr=np.array([r[0] for r in data]);out=[]
    for lo,hi in [(2019,2020),(2020,2022)]:
        tr=yr<lo;te=(yr>=lo)&(yr<hi);n=int(te.sum());rng=np.random.default_rng(20261227);ix=((rng.integers(0,n,size=(1000,math.ceil(n/30)))[:,:,None]+np.arange(30))%n).reshape(1000,-1)[:,:n]
        for g,name in enumerate(["BTC","ETH","XRP","LTC"]):
            a=X[tr,g];b=X[te,g];yt=Y[tr,g];y=Y[te,g];yb=y[ix];dec=[]
            for j,k in enumerate([2,4,8,8]):
                f=np.array([np.bincount(a[yt==a0,j],minlength=k)+.5 for a0 in [0,1]]);f/=f.sum(axis=1,keepdims=True);dec.append(f[1,b[:,j]]>f[0,b[:,j]])
            def ba(ok,y):return float((ok[y==0].mean()+ok[y==1].mean())/2)
            result=[];years=yr[te]
            for j,nn in enumerate(["LAST","RANK","LAST-RANK","LAST-LAG-RANK"]):
                p=dec[j];d=(p==y).astype(int)-(dec[0]==y).astype(int);b=d[ix];s=((b*(yb==0)).sum(axis=1)/(yb==0).sum(axis=1)+(b*(yb==1)).sum(axis=1)/(yb==1).sum(axis=1))/2
                result.append(dict(name=nn,ba=ba(p==y,y),delta=ba(d,y),lower=float(np.sort(s)[50]),flips=int((p!=dec[0]).sum()),repairs=int((d==1).sum()),harms=int((d==-1).sum()),years=[dict(year=int(k),ba=ba(p[years==k]==y[years==k],y[years==k])) for k in sorted(set(years))]))
            out.append(dict(asset=name,period=f"{lo}–{hi-1}",train=int(tr.sum()),test=n,results=result))
    return dict(fixtures="PASS",hashes=HASHES,trim=trim,results=out)
if __name__=="__main__":
    assert len(sys.argv)==7
    print(json.dumps(run(sys.argv[1:]),sort_keys=True,indent=2))

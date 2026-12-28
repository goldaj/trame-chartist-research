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


def fit(x,y,k):
    f=np.stack([np.bincount(x[y==a],minlength=k)+4/k for a in range(2)]);f/=f.sum(axis=1,keepdims=True)
    return f[1]/(f[0]+f[1])






from itertools import combinations_with_replacement,permutations
TRIP=list(combinations_with_replacement(range(8),3));index={x:i for i,x in enumerate(TRIP)}
def keys(own,p):
    # own length 3, peers rows 3 paths length 3, newest first
    op=sum(int(v)*(1<<j) for j,v in enumerate(own));q=tuple(sorted(sum(int(v)*(1<<j) for j,v in enumerate(row)) for row in p))
    d=sum(int(v)*(4**j) for j,v in enumerate(np.sum(p,axis=0)))
    return 120*op+index[q],64*op+d
def fixture():
    orbit=np.zeros(960,dtype=int);day=np.zeros(512,dtype=int);checks=0
    for i in range(4096):
        w=np.array([(i>>j)&1 for j in range(12)]).reshape(4,3);q,d=keys(w[0],w[1:]);orbit[q]+=1;day[d]+=1
        for perm in permutations(range(3)):assert keys(w[0],w[1:][list(perm)])==(q,d);checks+=1
        p=w[1:].copy();p[:,1]=np.roll(p[:,1],1);p[:,2]=np.roll(p[:,2],2);assert keys(w[0],p)[1]==d;checks+=1
    assert np.count_nonzero(orbit)==960 and np.count_nonzero(day)==512 and sum(orbit)==4096 and sum(day)==4096
    return orbit,day,checks
def certificate(f,k):
    n=f.sum(axis=1);a0,a1=f
    A=k*(a1*n[0]-a0*n[1]);C=k*(a1-a0)+n[0]-n[1]
    d4=A+4*C;d12=A+12*C
    assert np.array_equal(d4,(k*a1+4)*(n[0]+4)-(k*a0+4)*(n[1]+4))
    assert np.array_equal(d12,(k*a1+12)*(n[0]+12)-(k*a0+12)*(n[1]+12))
    diff=(d4>0)!=(d12>0);occ=f.sum(axis=0)>0;safe=12*np.abs(C)<k
    assert not np.any(diff&safe);assert not np.any(diff&(A==0))
    return dict(states=k,occupied=int(occ.sum()),safe=int(safe.sum()),differences=int(diff.sum()),differences_occupied=int((diff&occ).sum()),train_population_differences=int(f[:,diff].sum()),ties4=int((d4==0).sum()),ties12=int((d12==0).sum()))
def small_fixture():
    checks=flips=0
    for k in (2,3,7,32):
        for n0 in range(1,13):
            for n1 in range(1,13):
                for a0 in range(n0+1):
                    for a1 in range(n1+1):
                        A=k*(a1*n0-a0*n1);C=k*(a1-a0)+n0-n1;d4=A+4*C;d12=A+12*C
                        assert d4==(k*a1+4)*(n0+4)-(k*a0+4)*(n1+4)
                        assert d12==(k*a1+12)*(n0+12)-(k*a0+12)*(n1+12)
                        if (d4>0)==(d12>0):
                            assert all((A+q*C>0)==(d4>0) for q in range(4,13))
                        if 12*abs(C)<k or A==0:assert (d4>0)==(d12>0)
                        flips+=int((d4>0)!=(d12>0));checks+=1
    return checks,flips
def run(roots):
    orbit,day,checks=fixture();fchecks,fflips=small_fixture();ts,data,trim=read(roots);c=data[:,:,0];l=np.zeros((4,len(ts)),dtype=int);l[:,1:]=(c[:,1:]>c[:,:-1]).astype(int)
    valid=np.array([t for t in range(18,len(ts)-1) if ts[t+1]-ts[t-18]==19*86400])
    stamp=lambda y:int(dt.datetime(y,1,1,tzinfo=dt.timezone.utc).timestamp())
    table=np.zeros((4,2,len(ts)),dtype=int)
    for g in range(4):
        peers=[i for i in range(4) if i!=g]
        for t in range(2,len(ts)):table[g,:,t]=keys(l[g,[t,t-1,t-2]],l[peers][:,[t,t-1,t-2]])
    out=[]
    for lo in (2019,2020):
        tr=valid[ts[valid+1]<stamp(lo)];lab=l[:,tr+1]
        for g,asset in enumerate(["BTC","ETH","XRP","LTC"]):
            peers=[i for i in range(4) if i!=g]
            for j,(family,k) in enumerate([("TRAJ",960),("DAY",512)]):
                z=table[:,j][:,tr]
                f=np.stack([np.stack([np.bincount(z[i][lab[i]==a],minlength=k) for a in range(2)]) for i in peers]).sum(axis=0)
                assert f.sum()==3*len(tr)
                out.append(dict(asset=asset,train_before=lo,family=family,train_origins=len(tr),classes=f.sum(axis=1).tolist(),**certificate(f,k)))
    return dict(fixtures=4096,fixture_checks=checks,small_fixture_tables=fchecks,small_fixture_flips=fflips,exact_states=sum(a["states"] for a in out),hashes=HASHES,trim=trim,windows=out)
if __name__=="__main__":print(json.dumps(run(sys.argv[1:]),sort_keys=True,indent=2))

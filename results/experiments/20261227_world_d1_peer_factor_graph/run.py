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

def distributions(f):
    a,b,c,d=np.indices((2,2,2,2));cnt=b+c+d
    def marginal(inds):
        x=f.sum(axis=tuple(k for k in range(4) if k not in inds),keepdims=True)
        return np.broadcast_to(x,f.shape)
    A=marginal((0,));B=marginal((1,));C=marginal((2,));D=marginal((3,));AB=marginal((0,1));AC=marginal((0,2));AD=marginal((0,3));BC=marginal((1,2));CD=marginal((2,3))
    star=AB*AC*AD/A**2;path=AB*BC*CD/(B*C);rev=AD*CD*BC/(D*C)
    # correct reverse path denominator: internal vertices D and C, yes
    assert all(abs(q.sum()-1)<1e-12 for q in (star,path,rev))
    count=np.zeros((2,4))
    np.add.at(count,(a.ravel(),cnt.ravel()),f.ravel())
    return [A,count[a,cnt],f,star,path,rev]
fixture=np.arange(1,17,dtype=float).reshape((2,)*4);fixture/=fixture.sum()
p=distributions(fixture);q=distributions(fixture.transpose(0,3,2,1));assert np.allclose(p[3],q[3].transpose(0,3,2,1)) and np.allclose(p[4],q[5].transpose(0,3,2,1));assert not np.allclose(p[4],p[5])
def run(roots):
    ts,d,trim=read(roots);c=d[:,:,0];v=d[:,:,3];l=np.zeros((4,len(ts)),dtype=int);l[:,1:]=(c[:,1:]>c[:,:-1]).astype(int)
    valid=np.array([t for t in range(10,len(ts)-1) if ts[t+1]-ts[t-10]==11*86400 and np.min(v[:,t-10:t+1])>0]);out=[]
    names=["LAST","COUNT-FLAT","COUNT-PROJ","FULL","STAR","PATH","PATH-REV"]
    stamp=lambda y,m:int(dt.datetime(y,m,1,tzinfo=dt.timezone.utc).timestamp())
    for lo,hi in [(2019,2020),(2020,2022)]:
        start=stamp(lo,1);end=stamp(hi,1);tr=valid[ts[valid+1]<start];te=valid[(ts[valid+1]>=start)&(ts[valid+1]<end)]
        edges=np.r_[0,np.flatnonzero(np.diff(ts[te+1])!=86400)+1,len(te)];rng=np.random.default_rng(20261227+lo);parts=[]
        for b,z in zip(edges[:-1],edges[1:]):
            n=z-b;a=(rng.integers(0,n,(1000,math.ceil(n/30),1))+np.arange(30)[None,None,:])%n;parts.append(b+a.reshape(1000,-1)[:,:n])
        ix=np.concatenate(parts,axis=1)
        for g,asset in enumerate(["BTC","ETH","XRP","LTC"]):
            peers=[i for i in range(4) if i!=g];signs=l[[g]+peers];y=l[g,te+1];yt=l[g,tr+1]
            assert all(np.array_equal(signs[:,t],np.column_stack((signs[:,t],1-signs[:,t+1]))[:,0]) for t in valid)
            k=8*signs[0]+4*signs[1]+2*signs[2]+signs[3];cnt=4*signs[0]+signs[1:].sum(axis=0)
            fs=[];countflat=[]
            for a in (0,1):
                f=np.bincount(k[tr[yt==a]],minlength=16)+.25;f=f/f.sum();fs.append(distributions(f.reshape((2,)*4)))
                cf=np.bincount(cnt[tr[yt==a]],minlength=8)+.5;countflat.append(cf/cf.sum())
            def asdec(j):return (fs[1][j].ravel()[k[te]]>fs[0][j].ravel()[k[te]]).astype(int)
            dec=[asdec(0),(countflat[1][cnt[te]]>countflat[0][cnt[te]]).astype(int)]+[asdec(j) for j in range(1,6)]
            def ba(x):return float(.5*(x[y==0].mean()+x[y==1].mean()))
            def cmp(a,b):
                diff=(a==y).astype(int)-(b==y).astype(int);yy=y[ix];dd=diff[ix];nn0=(yy==0).sum(axis=1);nn1=(yy==1).sum(axis=1);ok=(nn0>0)&(nn1>0);bb=.5*((dd*(yy==0)).sum(axis=1)[ok]/nn0[ok]+(dd*(yy==1)).sum(axis=1)[ok]/nn1[ok])
                return dict(delta=ba(diff),lower=float(np.sort(bb)[int(.05*len(bb))]),repairs=[int(((diff==1)&(y==k)).sum()) for k in (0,1)],harms=[int(((diff==-1)&(y==k)).sum()) for k in (0,1)])
            result=[dict(name=n,ba=ba(dec[j]==y),vsLAST=cmp(dec[j],dec[0]),vsCOUNT=cmp(dec[j],dec[1])) for j,n in enumerate(names)]
            out.append(dict(asset=asset,lo=lo,hi=hi,train=len(tr),test=len(te),classes=[int((y==k).sum()) for k in (0,1)],support=int(len(set(k[tr]))),results=result))
    return dict(fixtures="PASS",hashes=HASHES,trim=trim,windows=out)
if __name__=="__main__":print(json.dumps(run(sys.argv[1:]),sort_keys=True,indent=2))

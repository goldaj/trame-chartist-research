"""H1 transport of peer net/gross coherence, exact rational returns."""
import os
os.environ["OPENBLAS_NUM_THREADS"]="1"
os.environ["OMP_NUM_THREADS"]="1"
os.environ["MKL_NUM_THREADS"]="1"
import numpy as np
import datetime as dt, calendar, hashlib, json, math, sys
from pathlib import Path
from fractions import Fraction
HASHES={
"2018-01":"007da2f49530adc43801bb53ea8965a80b2ec1e8cd6bd140a719bc86e8233d31",
"2018-02":"ebbca787208c4243d878d4e07c41ac4556ea3e5f58fa42bfc12672482a2e27be",
"2018-03":"74b794d2f2221925d3f62094b67de75989acd02a9094a027d7e69e253e35de0d",
"2018-04":"4922175b5b1702a71f4a15753ffe638d163f737c5878f7a9d2fe8923112d28d4",
"2018-05":"f8cd754629a336a713d871d752b9cd574d7871d8991c61d2ae4d73a7c205b5b9",
"2018-06":"cbbfcf080e1476ee9d88694774363b3b4ef428dec42e31102ca64ea3c5b4c31a",
"2018-07":"04a693658b7e06e172afebf06f31444c853688a0dd93193a05913c52f40d50fe",
"2018-08":"44512d29913715dbe653215516c27f162e7417f81450d0a96f3a47eeb6ff091b",
"2018-09":"262158769c85b18d66631cd40c3226fcedb4cdf5e1033b967f79f3d542d4da77",
"2018-10":"afe267689c5e5fe8dc683054a181439ffa6fb6730b26336bd9a3d48b5ed8d025",
"2018-11":"26956a649a77f091cf508f07c6c2640f3c640b78bf9730ae4aabef67a2d941da",
"2018-12":"a0cf4660c1a27fb54e7418bc72b32dcf226f91fee1b20d4af1e128a01bddfc15",
"2019-08":"221616f07d96e6a377e2e45422ede816bef930b075652a043e9f7523b99fb121",
"2019-09":"5d8dd5bac7ca82534f7de3f4303922843397bb3f8db2d7882eaed4d381f6cd2d",
"2019-11":"5fe3f9dbb257dd5e33e3a9a0f1f8c162dea3fd08bb4dad882d5bfb78e53997fd",
"2019-12":"ff3a4e886c00c7b72d98a1ff74a7656996a416a27ceb50e6e33fc882a3e84d79"}
MONTHS=["2019-08","2019-09","2019-11","2019-12"]
H={"BTC":{m:HASHES[m] for m in MONTHS},"LTC":dict(zip(MONTHS,["baa0f06a3a36976f0e9a54809f30460cffdabb6df4974d21bedb522cdaf9023b","36dd5d174dc1b58ecfbb657b2d7e559b5498fa2da63a094b5447e8d4e6306dac","0059645573760d4b0abf8f996dadfa2e7d61cc87d1a81cef239e3a6161a7dbd9","a50272c8e98d905d327b9ab5c9f705beb78b64285c8d2841f90f1192a8a49497"]))}
H["ETH"]={"2019-08":"abea507410fc259e2fbfdf2c792da56a288ecfbb27abd430458f37af6b98442d","2019-09":"f7fc2ce03792f4d4a1f565013f07eb3af05bbfabec669ebeeee9b119fe616d14","2019-11":"e69d3ed044f8995de15c22f639368c02715673b4d164487f0e21dce5a45d12a1","2019-12":"1556ea3774b4cf9c27a9e165e88af632a7888b9de514fcb0a591ded94cf89ccd"}
def read(roots):
    ts=[];vals=[]
    for i,asset in enumerate(["BTC","LTC","ETH"]):
        days=[];v=[]
        for m in MONTHS:
            y,mo=map(int,m.split("-"));raw=(Path(roots[i])/(m+".json")).read_bytes();assert hashlib.sha256(raw).hexdigest()==H[asset][m];a=json.loads(raw)["data"];assert a["pair"]==asset+"/USD"
            start=int(dt.datetime(y,mo,1,tzinfo=dt.timezone.utc).timestamp());n=calendar.monthrange(y,mo)[1]*24;assert len(a["ohlc"])==n
            for j,row in enumerate(a["ohlc"]):
                t=int(row["timestamp"]);assert t==start+j*3600
                o,h,l,c,vol=[float(row[k]) for k in ("open","high","low","close","volume")];assert 0<l<=min(o,c)<=max(o,c)<=h and vol>=0 and all(map(math.isfinite,(o,h,l,c,vol)))
                days.append(t);v.append([Fraction(row['close']),Fraction(row['high']),Fraction(row['low']),Fraction(row['open'])])
        if i==0:ts=days
        else:assert ts==days
        vals.append(v)
    return np.array(ts),np.array(vals,dtype=object)
def fit(x,y,k):
    f=np.stack([np.bincount(x[y==a],minlength=k)+4/k for a in range(2)]);f/=f.sum(axis=1,keepdims=True)
    return f[1]/(f[0]+f[1])




def high(x,h):
    assert len(h)==30
    q=sorted(h);return int(2*x>q[14]+q[15])
def bin5(r):
    n=sum(r);g=sum(map(abs,r))
    if n==0:return 2
    if 2*n < -g:return 0
    if n<0:return 1
    if 2*n>g:return 4
    return 3
def sgn(v):return int(v>0)-int(v<0)
def newfeat(d,t,g):
    ps=[j for j in range(3) if j!=g]
    r=[d[j,t,0]/d[j,t-1,0]-1 for j in ps]
    lag=[d[j,t-7,0]/d[j,t-8,0]-1 for j in ps]
    own=int(d[g,t,0]>d[g,t-1,0]);bits=[int(v>0) for v in r];cnt=3*own+sum(bits)
    z=bin5(r);rot=bin5([sgn(r[0])*abs(r[1]),sgn(r[1])*abs(r[0])])
    net=sgn(sum(r))+1;coh=0 if sum(r)==0 else 2 if z in (0,4) else 1
    weights=[2,2] if abs(r[0])==abs(r[1]) else [3,1] if abs(r[0])>abs(r[1]) else [1,3]
    return (5*own+z,3*own+net,5*cnt+z,5*own+rot,5*own+bin5(lag),3*own+coh,5*own+sum(x*y for x,y in zip(bits,weights)),z)
def gb(d,j,t):
    c,o,p=d[j,t,0],d[j,t,3],d[j,t-1,0];g=o-p;b=c-o
    assert g+b==c-p
    den=abs(g)+abs(b)
    return abs(g)/p,abs(b)/p,abs(c-p)/p,abs(g)/den if den else Fraction(0)
def rank2(x):
    return [2,2] if x[0]==x[1] else [3,1] if x[0]>x[1] else [1,3]
def gapfeat(d,t,g):
    ps=[j for j in range(3) if j!=g];l=int(d[g,t,0]>d[g,t-1,0]);bits=[int(d[j,t,0]>d[j,t-1,0]) for j in ps];cnt=3*l+sum(bits)
    a=[gb(d,j,t) for j in ps];wg,wb,wr,ws=[rank2([v[k] for v in a]) for k in range(4)]
    lag=[gb(d,j,t-7) for j in ps];wl=rank2([v[0] for v in lag]);wsl=rank2([v[3] for v in lag])
    vote=lambda w:sum(x*y for x,y in zip(bits,w))
    mx=max(v[0] for v in a);p=[b for b,v in zip(bits,a) if v[0]==mx];m=int(2*sum(p)>len(p))
    return (5*l+vote(wg),5*l+vote(wb),5*l+vote(wr),5*l+vote(ws),5*l+vote(wg[::-1]),5*l+vote(wl),2*l+m,2*cnt+m,5*l+vote(wsl))
def run(roots):
    fixtures=0
    for v in range(5):
        h=[Fraction(i%5) for i in range(30)]
        for a,b in [(1,0),(2,3),(7,-5)]:
            assert high(Fraction(v),h)==high(Fraction(a*v+b),[a*x+b for x in h]);fixtures+=1
    from itertools import product
    for r in product(range(-4,5),repeat=2):
        z=bin5(r);assert bin5([-v for v in r])==4-z and bin5([3*v for v in r])==z and bin5(r[::-1])==z;fixtures+=1
    for o,c,p in product(range(1,9),repeat=3):
        q=np.array([[[Fraction(p),Fraction(p),Fraction(p),Fraction(p)],[Fraction(c),Fraction(max(o,c)),Fraction(min(o,c)),Fraction(o)]]],dtype=object)
        g,b,r,z=gb(q,0,1);assert g>=0 and b>=0 and r>=0 and 0<=z<=1 and r<=g+b and gb(q*3,0,1)==(g,b,r,z);fixtures+=1
    for z in product(range(4),repeat=2):
        w=rank2(z);assert sum(w)==4 and rank2([-v for v in z])==w[::-1] and rank2([3*v for v in z])==w;fixtures+=1
    prefix=0
    ts,d=read(roots);c=d[:,:,0];l=np.zeros((3,len(ts)),dtype=int);l[:,1:]=(c[:,1:]>c[:,:-1]).astype(int)
    R=(d[:,1:,1]-d[:,1:,2])/c[:,:-1];A=np.abs(c[:,1:]-c[:,:-1])/c[:,:-1];X=R-A
    ar=np.zeros((3,len(ts),3),dtype=int)
    valid=np.array([t for t in range(34,len(ts)-1) if ts[t+1]-ts[t-34]==35*3600]);out=[]
    for i in range(3):
        for t in set(valid.tolist()+[int(t)-1 for t in valid]):
            assert ts[t]-ts[t-31]==31*3600
            for j,Z in enumerate((R,A,X)):
                ar[i,t,j]=high(Z[i,t-1],Z[i,t-31:t-1])
    start=int(dt.datetime(2019,11,1,tzinfo=dt.timezone.utc).timestamp());tr=valid[ts[valid+1]<start];te=valid[ts[valid+1]>=start];assert ts[tr[-1]+1]<ts[te[0]+1] and np.all(np.diff(ts[te+1])==3600)
    rng=np.random.default_rng(20261228);nn=len(te);ix=((rng.integers(0,nn,(1000,math.ceil(nn/24),1))+np.arange(24))%nn).reshape(1000,-1)[:,:nn]
    for g,asset in enumerate(["BTC","LTC","ETH"]):
        peers=[i for i in range(3) if i!=g];own=l[g];cnt=3*own+l[peers].sum(axis=0);y=own[te+1];yt=own[tr+1]
        r,a,x=ar[peers].sum(axis=0).T;ownr,owna,ownx=ar[g].T
        lagr,laga,lagx=np.roll(r,1),np.roll(a,1),np.roll(x,1)
        # Equal alphabets for counts and delayed variants; own/peer joint uses same 6 cells in each.
        keys=[own,cnt,3*cnt+r,3*cnt+a,3*cnt+x,3*cnt+lagr,3*cnt+lagx,2*cnt+ownr,2*cnt+owna,6*cnt+2*r+ownr,6*cnt+2*x+ownx,6*cnt+2*lagx+ownx]
        names=["LAST","COUNT","PEER-RANGE","PEER-ABS","PEER-EXCESS","LAG-RANGE","LAG-EXCESS","OWN-RANGE","OWN-ABS","JOINT-RANGE","JOINT-EXCESS","JOINT-LAG-EXCESS"];sizes=[2,6,18,18,18,18,18,12,12,36,36,36]
        arr=np.zeros((len(ts),8),dtype=int)
        for t in valid:
            arr[t]=newfeat(d,int(t),g)
            if t%31==0:
                assert newfeat(d[:,:t+1],int(t),g)==tuple(arr[t]);prefix+=1
        names+=["NET5","NET-SIGN","COUNT-NET5","ROT5","LAG5","ABS-COHERENCE","MAG-RANK","NET-ONLY"]
        sizes+=[10,6,30,10,10,6,10,5]
        keys+=list(arr.T)
        ga=np.zeros((len(ts),9),dtype=int)
        for t in valid:
            ga[t]=gapfeat(d,int(t),g)
            if t%31==0:assert gapfeat(d[:,:t+1],int(t),g)==tuple(ga[t])
        names+=["GAP-RANK","BODY-RANK","RETURN-RANK","GAP-SHARE","GAP-INV-ROT","GAP-LAG7","GAP-MAX","GAP-JOINT","SHARE-LAG7"]
        sizes+=[10,10,10,10,10,10,4,12,10];keys+=list(ga.T)
        assert np.array_equal(ga[valid,2],arr[valid,6])
        assert all(np.max(k[valid])<n and np.min(k[valid])>=0 for k,n in zip(keys,sizes))
        probs=np.array([fit(k[tr],yt,s)[k[te]] for k,s in zip(keys,sizes)]);dec=probs>.5
        def ba(a):return float((a[y==0].mean()+a[y==1].mean())/2)
        def cmp(a,b):
            diff=(a==y).astype(int)-(b==y).astype(int);yy=y[ix];dd=diff[ix];nn0=(yy==0).sum(axis=1);nn1=(yy==1).sum(axis=1);ok=(nn0>0)&(nn1>0);bb=.5*((dd*(yy==0)).sum(axis=1)[ok]/nn0[ok]+(dd*(yy==1)).sum(axis=1)[ok]/nn1[ok])
            return dict(delta=ba(diff),raw_delta=float(diff.mean()),lower=float(np.sort(bb)[int(.05*len(bb))]),repairs=[int(((diff==1)&(y==k)).sum()) for k in (0,1)],harms=[int(((diff==-1)&(y==k)).sum()) for k in (0,1)],flips=int((a!=b).sum()))
        result=[dict(name=z,ba=ba(dec[j]==y),raw=float((dec[j]==y).mean()),support=int(len(set(keys[j][tr]))),balanced_nll=ba(-np.log(np.where(y,probs[j],1-probs[j]))),vsLAST=cmp(dec[j],dec[0]),vsCOUNT=cmp(dec[j],dec[1]),vsRANGE=cmp(dec[j],dec[2]),vsABS=cmp(dec[j],dec[3]),vsLAGRANGE=cmp(dec[j],dec[5]),vsLAGEXCESS=cmp(dec[j],dec[6]),vsJOINTLAG=cmp(dec[j],dec[11]),vsNET=cmp(dec[j],dec[12]),vsROT=cmp(dec[j],dec[15]),vsLAG=cmp(dec[j],dec[16]),vsMAG=cmp(dec[j],dec[18]),vsGAP=cmp(dec[j],dec[20]),vsBODYRANK=cmp(dec[j],dec[21]),vsSHARE=cmp(dec[j],dec[23]),vsGAPINV=cmp(dec[j],dec[24]),vsGAPLAG=cmp(dec[j],dec[25]),vsSHARELAG=cmp(dec[j],dec[28])) for j,z in enumerate(names)]
        out.append(dict(asset=asset,train=len(tr),test=len(te),classes=[int((y==a).sum()) for a in (0,1)],code_differences=[int((k[te]!=v[te]).sum()) for k,v in ((r,a),(x,a),(r,lagr),(x,lagx))],counts=[np.bincount(v[te],minlength=3).tolist() for v in (r,a,x)],netDiag=dict(rotDiff=int((arr[te,0]!=arr[te,3]).sum()),lagDiff=int((arr[te,0]!=arr[te,4]).sum()),states=np.bincount(arr[te,0]%5,minlength=5).tolist(),trainDistinct=[len(set(arr[tr,j])) for j in range(8)]),gapDiag=dict(diff=[int((ga[te,0]!=ga[te,j]).sum()) for j in (1,2,3,4,5)],shareLag=int((ga[te,3]!=ga[te,8]).sum()),distinct=len(set(tuple(v) for v in dec)),unseen=[int(sum(v not in set(ga[tr,j]) for v in ga[te,j])) for j in range(9)]),results=result))
    return dict(fixtures=fixtures,prefix=prefix,hashes=H,train=len(tr),test=len(te),windows=out)
if __name__=="__main__":print(json.dumps(run(sys.argv[1:]),sort_keys=True,indent=2))


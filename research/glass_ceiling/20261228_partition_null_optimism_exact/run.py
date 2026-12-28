"""TRAME H1 alphabet transport. Arguments: four directories, frozen native 2018 Q1/2, Q3, Q4, 2019 months."""
import os
os.environ["OPENBLAS_NUM_THREADS"]="1"
os.environ["OMP_NUM_THREADS"]="1"
os.environ["MKL_NUM_THREADS"]="1"
import numpy as np
import datetime as dt, calendar, hashlib, json, math, sys
from pathlib import Path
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
}
def read(roots):
    rows={}
    for m,h in HASHES.items():
        y,mo=map(int,m.split("-"));root=roots[0 if mo<=6 else 1 if mo<=9 else 2]
        raw=(Path(root)/(m+".json")).read_bytes();assert hashlib.sha256(raw).hexdigest()==h,m
        data=json.loads(raw)["data"];assert data["pair"]=="BTC/USD"
        a=data["ohlc"];start=int(dt.datetime(y,mo,1,tzinfo=dt.timezone.utc).timestamp());n=calendar.monthrange(y,mo)[1]*24
        assert len(a)==n
        for i,z in enumerate(a):
            t=int(z["timestamp"]);assert t==start+i*3600 and t not in rows
            o,hi,lo,c,v=[float(z[k]) for k in ("open","high","low","close","volume")];assert all(map(math.isfinite,(o,hi,lo,c,v))) and 0<lo<=min(o,c)<=max(o,c)<=hi and v>=0
            rows[t]=(lo,hi,c,v)
    return rows





from itertools import combinations
from functools import lru_cache
from fractions import Fraction
from math import comb
@lru_cache(maxsize=None)
def increment(N,K,m,N0,N1):
    if not m:return Fraction(0)
    den=comb(N,m);mass=0;num=0
    for z in range(max(0,m-(N-K)),min(m,K)+1):
        p=comb(K,z)*comb(N-K,m-z);mass+=p;num+=p*max((m-z)*N1,z*N0)
    assert mass==den
    baseline=Fraction(m*max((N-K)*N1,K*N0),N)
    gain=(Fraction(num,den)-baseline)/int(2*N0*N1)
    assert gain>=0
    return gain
def fixture():
    checks=0;cases=0
    for N in range(1,9):
        for K in range(N+1):
            N0=N-K+1;N1=K+2;zset=list(combinations(range(N),K))
            for m in range(N+1):
                total=0
                for pos in zset:
                    z=sum(i<m for i in pos)
                    total+=max((m-z)*N1,z*N0)+max((N-m-(K-z))*N1,(K-z)*N0)-max((N-K)*N1,K*N0)
                    checks+=1
                assert Fraction(total,len(zset)*2*N0*N1)==increment(N,K,m,N0,N1)+increment(N,K,N-m,N0,N1)
                cases+=1
            assert increment(N,K,N,N0,N1)==0
    return cases,checks
def counts(x,y,k):
    return np.stack([np.bincount(x[y==i],minlength=k) for i in (0,1)])
def maxba(f):
    n=f.sum(axis=1);assert min(n)>0;return float(np.maximum(f[0]/n[0],f[1]/n[1]).sum()/2)
def run(roots):
    rows=read(roots);ts=np.array(sorted(rows));w=np.array([rows[t] for t in ts]);low,high,c,vol=w.T
    r=np.r_[0,np.log(c[1:]/c[:-1])];amp=np.abs(r);rngv=np.log(high/low);u=np.r_[0,(np.diff(c)>0).astype(int)]
    valid=np.array([t for t in range(33,len(ts)-1) if ts[t+1]-ts[t-33]==34*3600]);tt=ts[valid+1];y=u[valid+1];last=u[valid]
    assert np.all(np.diff(tt)==3600)
    def key(t):
        word=sum(int(v)<<(7-j) for j,v in enumerate(u[t-7:t+1]))
        assert word%2==u[t]
        a=int(amp[t]>np.median(amp[t-32:t]));v=int(vol[t]>np.median(vol[t-32:t]));g=int(rngv[t]>np.median(rngv[t-32:t]));p=int(c[t]>(high[t]+low[t])/2)
        return [u[t],word,4*word+2*a+v,16*word+8*a+4*v+2*g+p]
    x=np.array([key(t) for t in valid]);sizes=[2,256,1024,4096];names=["LAST","WORD8","WORD8-AV","WORD8-AVRP"]
    fs=[counts(x[:,j],y,k) for j,k in enumerate(sizes)];parents=[np.arange(2),np.arange(256)%2,np.arange(1024)//4%2,np.arange(4096)//16%2];N0,N1=map(int,fs[0].sum(axis=1));base=maxba(fs[0]);out=[]
    for j,f in enumerate(fs):
        occ=f.sum(axis=0);by=[Fraction(0) for _ in range(4)];nby=[0]*4
        for cell,m in enumerate(occ):
            if not m:continue
            parent=int(parents[j][cell]);N=int(fs[0][:,parent].sum());K=int(fs[0][1,parent]);m=int(m);i=0 if m==1 else 1 if m<=5 else 2 if m<=10 else 3
            by[i]+=increment(N,K,m,N0,N1);nby[i]+=m
        gain=float(sum(by));obs=maxba(f)
        out.append(dict(name=names[j],n=len(y),support=int((occ>0).sum()),observed_train=obs,expected_null=base+gain,expected_gain=gain,observed_gain=obs-base,expected_fraction=gain/(obs-base) if obs>base else None,expected_gain_by_cell_size=list(map(float,by)),origins_by_cell_size=nby))
    cases,checks=fixture();return dict(hashes=HASHES,fixture_cases=cases,fixture_permutations=checks,cache_size=increment.cache_info().currsize,results=out)
if __name__=="__main__":print(json.dumps(run(sys.argv[1:]),sort_keys=True,indent=2))

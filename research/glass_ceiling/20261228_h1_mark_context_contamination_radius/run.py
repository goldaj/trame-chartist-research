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
"2018-12":"a0cf4660c1a27fb54e7418bc72b32dcf226f91fee1b20d4af1e128a01bddfc15"}
def read(roots):
    rows={}
    for m,h in HASHES.items():
        y,mo=map(int,m.split("-"));root=roots[3 if y==2019 else 0 if mo<=6 else 1 if mo<=9 else 2]
        raw=(Path(root)/(m+".json")).read_bytes();assert hashlib.sha256(raw).hexdigest()==h,m
        data=json.loads(raw)["data"];assert data["pair"]=="BTC/USD"
        a=data["ohlc"];start=int(dt.datetime(y,mo,1,tzinfo=dt.timezone.utc).timestamp());n=calendar.monthrange(y,mo)[1]*24
        assert len(a)==n
        for i,z in enumerate(a):
            t=int(z["timestamp"]);assert t==start+i*3600 and t not in rows
            o,hi,lo,c,v=[float(z[k]) for k in ("open","high","low","close","volume")];assert all(map(math.isfinite,(o,hi,lo,c,v))) and 0<lo<=min(o,c)<=max(o,c)<=hi and v>=0
            from decimal import Decimal
            vals=[Decimal(str(z[k]))*100_000_000 for k in ("open","high","low","close")]
            assert all(v==v.to_integral_value() for v in vals)
            rows[t]=tuple(int(v) for v in vals)
    return rows





def mark(a,b):
    o,h,l,c=a;on,hn,ln,cn=b
    y=int(cn>c);return (int(y==int(2*cn>h+l)),int(y==int(hn+ln>2*c)),int(y==int(hn+ln>h+l)))
def fixture():
    from itertools import product
    count=0;disagree=0
    candles=[(o,h,l,c) for o,h,l,c in product(range(1,5),repeat=4) if l<=min(o,c)<=max(o,c)<=h]
    for r in candles:
        for q in candles:
            a=mark(r,q);p=tuple(3*z+5 for z in r);k=tuple(3*z+5 for z in q)
            assert a==mark(p,k);count+=1;disagree+=int(a[0]!=a[1])
    assert count==2500 and disagree>0
    return count,disagree
def D(n0,n1,N0,N1,K): return (K*n1+4)*(N0+4)-(K*n0+4)*(N1+4)
def radius(n0,n1,N0,N1,K):
    d=D(n0,n1,N0,N1,K);need=d if d>0 else 1-d
    moves=[(K*(N0+4),n1),(K*(N1+4),N0-n0)] if d>0 else [(K*(N0+4),N1-n1),(K*(N1+4),n0)]
    used=0
    for g,c in sorted(moves,reverse=True):
        n=min(c,(need+g-1)//g);used+=n;need-=n*g
        if need<=0:return used
    return None
def check():
    n=0
    for K in (2,4,8,16,64):
        for N0 in range(1,9):
            for N1 in range(1,9):
                for a in range(N0+1):
                    for b in range(N1+1):
                        d=D(a,b,N0,N1,K)>0
                        q=min((abs(x-a)+abs(y-b) for x in range(N0+1) for y in range(N1+1) if (D(x,y,N0,N1,K)>0)!=d),default=None)
                        assert q==radius(a,b,N0,N1,K)
                        n+=1
    return n
def run(roots):
    fixtures=fixture();checks=check();rows=read(roots);ts=np.array(sorted(rows));a=np.array([rows[t] for t in ts]);c=a[:,3]
    valid=np.array([t for t in range(19,len(ts)-1) if ts[t+1]-ts[t-19]==20*3600]);tt=ts[valid+1];y=(c[valid+1]>c[valid]).astype(int);last=(c[valid]>c[valid-1]).astype(int)
    body=(a[valid,3]>a[valid,0]).astype(int);rich=8*last+4*body+2*(2*a[valid,3]>a[valid,1]+a[valid,2])+(c[valid]>c[valid-3])
    cur=np.asarray([mark(a[t-1],a[t]) for t in valid]);lag=np.asarray([mark(a[t-2],a[t-1]) for t in valid]);aa,bb,cc=cur.T
    mask=4*aa+2*bb+cc;cnt=cur.sum(axis=1);lagmask=4*lag[:,0]+2*lag[:,1]+lag[:,2];lagcnt=lag.sum(axis=1)
    names=["LAST","START","ARRIVE","JOINT","COUNT","LAG-JOINT","LAG-COUNT","RICH","RICH-COUNT","RICH-LAG-COUNT","BODY"];sizes=[2,4,4,16,8,16,8,16,64,64,4]
    xs=[last,2*last+aa,2*last+bb,8*last+mask,4*last+cnt,8*last+lagmask,4*last+lagcnt,rich,4*rich+cnt,4*rich+lagcnt,2*last+body]
    assert len(tt)==8740 and len(HASHES)==12
    stamp=lambda m:int(dt.datetime(2018 if m<=12 else 2019,(m-1)%12+1,1,tzinfo=dt.timezone.utc).timestamp())
    out=[]
    for name,lo,hi in [("FULL",1,13),("Q1",1,4),("Q2",4,7),("Q3",7,10),("Q4",10,13)]:
        te=(tt>=stamp(lo))&(tt<stamp(hi));z=y[te];N0=int((z==0).sum());N1=int((z==1).sum());tables=[]
        for K,x in zip(sizes,xs):
            a0=np.bincount(x[te][z==0],minlength=K);a1=np.bincount(x[te][z==1],minlength=K)
            tables.append([(int(n0+n1),radius(int(n0),int(n1),N0,N1,K),D(int(n0),int(n1),N0,N1,K)>0,i//(K//2)) for i,(n0,n1) in enumerate(zip(a0,a1))])
        def dist(t):
            t=[a for a in t if a[0]>0];r=sorted(a[1] for a in t if a[1] is not None)
            return dict(cells=len(t),mass=sum(a[0] for a in t),min=min(r,default=None),median_radius=r[(len(r)-1)//2] if r else None,inf=len(t)-len(r),cell_counts=[sum(a[1] is not None and a[1]<=k for a in t) for k in (1,2,5,10)],train_mass=[sum(a[0] for a in t if a[1] is not None and a[1]<=k) for k in (1,2,5,10)])
        out.append(dict(name=name,N=[N0,N1],results=[dict(name=n,all=dist(t),divergent=dist([a for a in t if a[2]!=tables[0][a[3]][2]])) for n,t in zip(names,tables)]))
    return dict(fixtures=fixtures,checks=checks,hashes=HASHES,windows=out)
if __name__=="__main__":print(json.dumps(run(sys.argv[1:]),sort_keys=True,indent=2))

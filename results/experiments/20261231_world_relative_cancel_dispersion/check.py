"""Relative midpoint level contacts across four assets, matched previous closes."""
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


NAMES=["LAST","COUNT","PEER-LIFO","LAG-LIFO","PEER-FIFO","LAG-FIFO","PEER-GAP","LAG-GAP"]
DISPLAY={}
SIZES=[2,8]+[8]*6
def BA(v,y):return .5*(v[...,y==0].mean(axis=-1)+v[...,y==1].mean(axis=-1))
def sg(x):return int(x>0)-int(x<0)

def moments(v,fifo):
    q=[];m=a=b=0
    for i,x in enumerate(v):
        while x and q and sg(q[0][1])!=sg(x):
            k=0 if fifo else len(q)-1; at,z=q[k];mass=min(abs(x),abs(z));age=i-at
            m+=mass;a+=mass*age;b+=mass*age*age;x-=sg(x)*mass;z-=sg(z)*mass
            if z:q[k]=(at,z)
            else:q.pop(k)
        if x:q.append((i,x))
    residual=sum(z for _,z in q)
    assert residual==sum(v) and 2*m==sum(map(abs,v))-abs(residual)
    return m,a,b,residual
def var(z):
    m,a,b,_=z
    return (b*m-a*a)/(m*m) if m else 0
def vn(z):return 0 if not z[0] else 1 if var(z)<1 else 2 if var(z)<4 else 3
def mn(z):return 0 if not z[0] else 1 if z[1]<2*z[0] else 2 if z[1]<4*z[0] else 3
def dn(a,b):
    if not a[0]:return 0
    de=var(a)-var(b)
    return 1 if de< -1e-9 else 3 if de>1e-9 else 2
def shape(v):
    a,b=moments(v,False),moments(v,True);w=v[1:7]+v[:1]+v[7:];c,d=moments(w,False),moments(w,True)
    assert a[0]==b[0]==c[0]==d[0]
    return (vn(a),vn(b),mn(a),mn(b),dn(a,b),dn(c,d))

def quant(a,b):
    v=(b-a)/a*10**6
    return sg(v)*max(int(v!=0),int(abs(v)+Fraction(1,2)))
def local(v):
    a,b=moments(v,False),moments(v,True)
    return (vn(a),vn(b),dn(a,b))
def rel(a,P):
    if a==0 or any(x==0 for x in P):return 0
    return 2+sg(a-sorted(P)[1])
def scores(q,Z,i,g):
    s=int(q[g,i]>0);ps=[j for j in range(4) if j!=g]
    return [s,4*s+sum(q[k,i]>0 for k in ps),*(4*s+rel(int(Z[g,i,k]),[int(Z[j,i-lag,k]) for j in ps]) for k in range(3) for lag in (0,1))]
def fixture():
    n=0;diff=[0]*3
    for v in product((-1,0,1),repeat=8):
        v=list(v);a=local(v)
        assert a==local([-x for x in v])==local([2*x for x in v])
        peers=[local(v[j:]+v[:j]) for j in (1,2,3)];lag=[local(v[j:]+v[:j]) for j in (2,3,4)]
        for k in range(3):
            r=rel(a[k],[x[k] for x in peers])
            assert r==rel(a[k],[x[k] for x in peers[::-1]])
            diff[k]+=r!=rel(a[k],[x[k] for x in lag])
        n+=1
    assert rel(1,[0,1,3])==0 and rel(1,[1,1,3])==2 and rel(3,[1,1,2])==3
    return dict(words=n,distinct=diff)
def run(roots):
    ts,d,trim=read(roots);assert all(x>0 for x in d[:,:,4].flat),'positive volume required';stamp=lambda y,m=1:int(dt.datetime(y,m,1,tzinfo=dt.timezone.utc).timestamp())
    q=np.zeros(d.shape[:2],dtype=int)
    Z=np.zeros((*d.shape[:2],3),dtype=int)
    for g in range(4):
        for i in range(1,len(ts)):
            q[g,i]=sg(d[g,i,0]-d[g,i-1,0])
            if i>=8:Z[g,i]=local([quant(d[g,k-1,0],d[g,k,0]) for k in range(i-7,i+1)])
    ix=np.arange(32,len(ts)-1);T=ts[ix+1];tr=T<stamp(2018,7)
    Y=(d[:,ix+1,0]>d[:,ix,0]).astype(int)
    X=np.array([[scores(q,Z,i,g) for i in ix] for g in range(4)])
    assert np.all((X>=0)&(X<np.array(SIZES))) and tr.sum()==148
    pre=0
    for g in range(4):
        for j,i in enumerate(ix[::31]):
            assert list(X[g,j*31])==scores(q[:,:i+1],Z[:,:i+1],i,g);pre+=1
    def learn(x,y,k):
        f=np.stack([np.bincount(x[y==b],minlength=k) for b in (0,1)])
        freq=f+4/k;freq=freq/freq.sum(axis=1,keepdims=True)
        return (freq[1]>freq[0]).astype(int),np.min(f,axis=0)>=5
    output=[]
    for g,asset in enumerate(["BTC","ETH","XRP","LTC"]):
        y=Y[g];x=X[g];base=learn(x[tr,0],y[tr],2)[0][x[:,0]]
        P={"LAST":base,"COUNT":learn(x[tr,1],y[tr],8)[0][x[:,1]]};supports={}
        for j,name in enumerate(NAMES[2:],2):
            k=SIZES[j];v,sp=learn(x[tr,j],y[tr],k);z=x[:,j]
            P[name]=np.where(sp[z],v[z],base);supports[name]=sp
        for j,(lo,hi) in enumerate([(2019,2020),(2020,2022)]):
            te=(T>=stamp(lo))&(T<stamp(hi));y2=y[te];n=len(y2)
            rng=np.random.default_rng(20261229+g*2+j);bi=((rng.integers(0,n,size=(1000,math.ceil(n/30)))[:,:,None]+np.arange(30))%n).reshape(1000,-1)[:,:n]
            qy=y2[bi];n0=(qy==0).sum(axis=1);n1=(qy==1).sum(axis=1);assert min(n0)>0 and min(n1)>0
            def bd(v):
                w=v[bi];bt=.5*((w*(qy==0)).sum(axis=1)/n0+(w*(qy==1)).sum(axis=1)/n1);return float(np.sort(bt)[50])
            def cmp(v,b):
                diff=v-b;return dict(delta=float(BA(diff,y2)),lower=bd(diff),R=int((diff==1).sum()),D=int((diff==-1).sum()),byClass=[dict(R=int(((diff==1)&(y2==a)).sum()),D=int(((diff==-1)&(y2==a)).sum())) for a in range(2)])
            Q={k:(v[te]==y2).astype(int) for k,v in P.items()};results=[]
            for k,name in enumerate(NAMES):
                m=Q[name];r=dict(name=name,ba=float(BA(m,y2)),absoluteLower=bd(m))
                if name in supports:
                    cells=x[te,k];ns=supports[name]
                    c0=np.bincount(cells[y2==0],minlength=SIZES[k]);c1=np.bincount(cells[y2==1],minlength=SIZES[k])
                    best=np.maximum(c0/(2*int((y2==0).sum())),c1/(2*int((y2==1).sum())))
                    miss=~ns[cells];fallback=((base[te]==y2)&miss)
                    ceiling=float(best[ns].sum()+.5*(fallback[y2==0].mean()+fallback[y2==1].mean()))
                    assert ceiling+1e-12>=r["ba"]
                    r.update(vsLAST=cmp(m,Q["LAST"]),vsCOUNT=cmp(m,Q["COUNT"]),support=int(ns[cells].sum()),oracle=float(best.sum()),oracleSupported=ceiling )
                if k>=2:
                    j2=k+1 if k%2==0 else k-1
                    r['vsMatchedLevel']=cmp(m,Q[NAMES[j2]])
                    r['pairedDifferentCode']=int((x[te,k]!=x[te,j2]).sum())
                r['name']=DISPLAY.get(name,name);results.append(r)
            output.append(dict(asset=asset,lo=lo,hi=hi,n=n,results=results))
    return dict(train=int(tr.sum()),fixtures=fixture(),prefix=pre,hashes=HASHES,trim=trim,windows=output,npVersion=np.__version__,python=sys.version.split()[0])
if __name__=="__main__":print(json.dumps(run(sys.argv[1:]),sort_keys=True,indent=2))


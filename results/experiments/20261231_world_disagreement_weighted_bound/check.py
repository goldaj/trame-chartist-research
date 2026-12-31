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


ROUTERS=["LAST","COUNT","CAL-PICK","SIDE32","GLOBAL32","SHRINK32","BOUND32","BOUND32-LAG"]
def run(roots):
    ts,d,trim=read(roots);stamp=lambda y,m=1:int(dt.datetime(y,m,1,tzinfo=dt.timezone.utc).timestamp())
    signs=(d[:,1:,0]>d[:,:-1,0]).astype(int)
    ix=np.arange(32,len(ts)-1);T=ts[ix+1];tr=T<stamp(2018,7);cal=(T>=stamp(2018,7))&(T<stamp(2019));assert tr.sum()==148 and cal.sum()==184
    Y=signs[:,ix];pre=0;output=[]
    def feat(g,ss,i):
        l=int(ss[g,i-1]);return (l,l*4+sum(ss[k,i-1] for k in range(4) if k!=g))
    def learn(x,y,k):
        f=np.stack([np.bincount(x[y==b],minlength=k) for b in (0,1)])
        freq=f+4/k;freq=freq/freq.sum(axis=1,keepdims=True)
        return (freq[1]>freq[0]).astype(int)
    for g,asset in enumerate(["BTC","ETH","XRP","LTC"]):
        y=Y[g];x=np.array([feat(g,signs,i) for i in ix]);assert np.all((x>=0)&(x<np.array([2,8])))
        for j,i in enumerate(ix[::31]):assert tuple(x[j*31])==feat(g,signs[:,:i],i);pre+=1
        L=learn(x[tr,0],y[tr],2);C=learn(x[tr,1],y[tr],8);P=np.array([L[x[:,0]],C[x[:,1]]]).T
        w=tr.sum()/(2*np.bincount(y[tr],minlength=2));maxw=max(w);cp=P[cal];cy=y[cal]

        stats=[[],[]]
        for (b,a),t in zip(cp,cy):
            if b!=a:stats[b].append(w[t]*(int(a==t)-int(b==t)))
        frozen=[len(a)>=5 and sum(a)>0 for a in stats]
        def gate(p,t,name):
            hist=[[],[]];glob=[];pending=[None,None];lag=name.endswith("LAG")
            def update(b,a,t):
                if b==a:return
                v=w[t]*(int(a==t)-int(b==t))/maxw
                if lag:
                    p=pending[b];pending[b]=v
                    if p is None:return
                    v=p
                hist[b].append(v);glob.append(v)
                if len(hist[b])>32:hist[b].pop(0)
                if len(glob)>32:glob.pop(0)
            for (b,a),z in zip(cp,cy):update(b,a,z)
            out=[]
            for (b,a),z in zip(p,t):
                n=len(hist[b]);m=sum(hist[b])/n if n else 0;g=sum(glob)/len(glob) if glob else 0;shr=(sum(hist[b])+8*g)/(n+8);margin=math.sqrt(2*math.log(10)/n) if n else math.inf
                yes=name=="COUNT" or name=="CAL-PICK" and frozen[b] or name=="SIDE32" and n>=5 and m>0 or name=="GLOBAL32" and len(glob)>=5 and g>0 or name=="SHRINK32" and n>=5 and shr>0 or name.startswith("BOUND") and n>=5 and m>margin
                out.append(a if yes and b!=a and name!="LAST" else b);update(b,a,z)
            return np.array(out)
    

        for j,(lo,hi) in enumerate([(2019,2020),(2020,2022)]):
            te=(T>=stamp(lo))&(T<stamp(hi));y2=y[te];n=len(y2);p=P[te];raw=np.array([gate(p,y2,name) for name in ROUTERS]);assert np.array_equal(raw[:2],p.T)
            for k,name in enumerate(ROUTERS):
                assert np.array_equal(raw[k,:25],gate(p[:25],y2[:25],name))
                assert raw[k,0]==gate(p[:1],1-y2[:1],name)[0]

            rng=np.random.default_rng(20261229+g*2+j);bi=((rng.integers(0,n,size=(1000,math.ceil(n/30)))[:,:,None]+np.arange(30))%n).reshape(1000,-1)[:,:n]
            qy=y2[bi];n0=(qy==0).sum(axis=1);n1=(qy==1).sum(axis=1);assert min(n0)>0 and min(n1)>0
            def bd(v):
                w=v[bi];bt=.5*((w*(qy==0)).sum(axis=1)/n0+(w*(qy==1)).sum(axis=1)/n1);return float(np.sort(bt)[50])
            def cmp(v,b):
                diff=v-b;return dict(delta=float(BA(diff,y2)),lower=bd(diff),R=int((diff==1).sum()),D=int((diff==-1).sum()),byClass=[dict(R=int(((diff==1)&(y2==a)).sum()),D=int(((diff==-1)&(y2==a)).sum())) for a in range(2)])


            results=[]
            for k,name in enumerate(ROUTERS):
                v=(raw[k]==y2).astype(int);r=dict(name=name,ba=float(BA(v,y2)),absoluteLower=bd(v),vsLAST=cmp(v,(raw[0]==y2).astype(int)),vsCOUNT=cmp(v,(raw[1]==y2).astype(int)))
                if k>=3:r["vsCAL"]=cmp(v,(raw[2]==y2).astype(int))
                if k>=4:r["vsSIDE"]=cmp(v,(raw[3]==y2).astype(int))
                if k==7:r["vsACTUAL"]=cmp(v,(raw[6]==y2).astype(int))
                results.append(r)
            output.append(dict(asset=asset,lo=lo,hi=hi,n=n,calDisagreements=[len(a) for a in stats],results=results))
    return dict(train=int(tr.sum()),cal=int(cal.sum()),prefix=pre,hashes=HASHES,trim=trim,windows=output,npVersion=np.__version__,python=sys.version.split()[0])
if __name__=="__main__":print(json.dumps(run(sys.argv[1:]),sort_keys=True,indent=2))

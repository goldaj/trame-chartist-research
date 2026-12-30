"""Antecedent market projection; causal closed-day data."""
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









def BA(v,y):return .5*(v[...,y==0].mean(axis=-1)+v[...,y==1].mean(axis=-1))



def bucket(a,b):
    if b==0:return 3
    return 0 if 3*a<b else 2 if 3*a>2*b else 1
def mass(q,p):
    z=[abs(int(v))**p for v in q]
    return (sum(w for v,w in zip(q,z) if v>0),sum(z))
def ratio(q,p):
    a,b=mass(q,p)
    return Fraction(abs(2*a-b),2*b) if b else Fraction(0)
def rank(w):
    out=[2+2*sum(v<z for v in w)+sum(v==z for v in w)-1 for z in w]
    assert sum(out)==12 and all(2<=v<=6 for v in out)
    return out
def token(s,w):return sum(u*v for u,v in zip(s,w))
def ret(r):
    a=abs(r)*10**6
    return (int(r>0)-int(r<0))*max(int(r!=0),(2*a.numerator+a.denominator)//(2*a.denominator))
def res_features(v,m,m_lag):
    r=[a-b for a,b in zip(v,m)];rl=[a-b for a,b in zip(v,m_lag)];rr=[a-b for a,b in zip(v,m[::-1])]
    assert all(a+b==c for a,b,c in zip(r,m,v))
    l=int(v[-1]>0);Q=lambda x:bucket(*mass(x,2));L=lambda x:bucket(*mass(x,1))
    half=lambda x:4*Q(x[:4])+Q(x[4:])
    u=Q(r);n=sum(x>0 for x in r)
    return [4*l+u,4*l+L(r),16*l+half(r),4*l+Q(m),12*l+3*u+n//3,16*l+4*u+Q(m),4*l+Q(rl),16*l+half(rl),4*l+Q(rr),16*l+half(rr)]
RES_NAMES=["RES-Q","RES-L","RES-HALF","FACTOR-Q","RES-COUNT","RES-FACTOR","RES-LAG7","RES-HALF-LAG7","RES-REV","RES-HALF-REV"]
def features(q,i,g):
    v=q[g,i-7:i+1]
    l=int(v[-1]>0);ps=[h for h in range(4) if h!=g]
    s=[int(q[h,i]>0) for h in ps]
    a=[ratio(q[h,i-7:i+1],2) for h in ps]
    b=[ratio(q[h,i-7:i+1],1) for h in ps]
    lag=[ratio(q[h,i-14:i-6],2) for h in ps]
    w=rank(a)
    med=lambda j:sorted(q[h,j] for h in ps)[1]
    m=[med(j) for j in range(i-7,i+1)];ml=[med(j) for j in range(i-14,i-6)]
    return [l,4*l+sum(s),4*l+bucket(*mass(v,2)),16*l+4*bucket(*mass(v[:4],2))+bucket(*mass(v[4:],2)),13*l+token(s,w),13*l+token(s,rank(b)),13*l+token(s,w[1:]+w[:1]),13*l+token(s,rank(lag))]+res_features(v,m,ml)
def date_pool(x,y,k):
    assert x.shape==y.shape and x.shape[0]==3
    rows=np.zeros((2,k),dtype=int);dates=np.zeros((2,k),dtype=int);weight=np.zeros((2,k),dtype=int)
    for i in range(x.shape[1]):
        xx=x[:,i];yy=y[:,i]
        for c in set(xx):
            v=yy[xx==c];n=len(v);assert 6%n==0
            c0=int((v==0).sum());c1=n-c0
            rows[:,c]+=[c0,c1];dates[:,c]+=[int(c0>0),int(c1>0)];weight[:,c]+=[6*c0//n,6*c1//n];assert 6*c0//n+6*c1//n==6
    assert np.all(dates<=rows)
    freq=weight.astype(float)/6+4/k;freq/=freq.sum(axis=1,keepdims=True)
    return (freq[1]>freq[0]).astype(int),np.min(dates,axis=0)>=5
def fixture():
    n=0
    for v in product(range(-2,3),repeat=4):
        for p in (1,2):
            a,b=mass(v,p);k=bucket(a,b)
            assert k==bucket(*mass([3*x for x in v],p))==bucket(*mass(v[::-1],p))
            assert bucket(*mass([-x for x in v],p))==(3 if k==3 else 2-k)
            assert ratio(v,p)==ratio([-x for x in v],p)==ratio([3*x for x in v],p)
            n+=1
    for v in product(range(2),repeat=6):
        x=np.array(v[:3])[:,None];y=np.array(v[3:])[:,None]
        assert all(np.array_equal(a,b) for a,b in zip(date_pool(x,y,2),date_pool(x[::-1],y[::-1],2)))
        assert all(0<=token(s,rank(v[:3]))<=12 for s in product(range(2),repeat=3))
        n+=1
    return n
def residual_fixture():
    n=0
    for v in product((-1,0,1),repeat=4):
        for m in product((-1,0,1),repeat=4):
            r=[a-b for a,b in zip(v,m)]
            assert all(a+b==c for a,b,c in zip(r,m,v))
            assert r==[a+9-(b+9) for a,b in zip(v,m)]
            assert [-x for x in r]==[-a+b for a,b in zip(v,m)]
            assert bucket(*mass(r,2))==bucket(*mass(r[::-1],2))
            assert all(a==0 for a in [x-x for x in v])
            assert bucket(*mass(v,2))==bucket(*mass([x-0 for x in v],2))
            assert sorted(m)==sorted(m[::-1])
            n+=1
    return n
# Local market projection fitted on the antecedent 24-day disjoint window
NAMES=["LAST","COUNT","RES-Q","BETA-Q","AFF-Q","BETA-L","AFF-L","BETA-CAT","JOINT","ROT","LAG7"]
SIZES=[2,8,8,8,8,8,8,8,32,8,8]
def share(t):
    assert all(x>=0 for x in t)
    z=sum(t)
    return [x/z for x in t] if z else [Fraction(1,4)]*4
def sg(x):
    return int(x>0)-int(x<0)
def project(v,m,aff=False):
    v=list(map(int,v));m=list(map(int,m));n=len(v)
    vm=sum(x*y for x,y in zip(v,m));mm=sum(x*x for x in m)
    sv,sm=sum(v),sum(m)
    d=n*mm-sm*sm if aff else mm
    if not d:return Fraction(1),Fraction(0),False
    b=Fraction(n*vm-sv*sm,d) if aff else Fraction(vm,d)
    a=Fraction(sv,n)-b*Fraction(sm,n) if aff else Fraction(0)
    return b,a,True
def residual(v,m,f):
    b,a,_=f;d=math.lcm(a.denominator,b.denominator)
    u=int(a*d);w=int(b*d)
    return [d*int(x)-w*int(y)-u for x,y in zip(v,m)]
def bcat(f):
    b,a,ok=f
    return 3 if not ok else 0 if b<Fraction(1,2) else 2 if b>Fraction(3,2) else 1
def scores(q,t,s,h,i,g):
    v=list(q[g,i-7:i+1]);l=int(v[-1]>0);ps=[j for j in range(4) if j!=g]
    med=lambda z:sorted(q[p,z] for p in ps)[1]
    m=[med(z) for z in range(i-7,i+1)];ml=[med(z) for z in range(i-14,i-6)]
    pv=list(q[g,i-31:i-7]);pm=[med(z) for z in range(i-31,i-7)];assert len(pv)==len(pm)==24
    f=project(pv,pm);g1=project(pv,pm,True)
    r=[a-b for a,b in zip(v,m)];rq=bucket(*mass(r,2));p=residual(v,m,f);a=residual(v,m,g1)
    b=bucket(*mass(p,2));c=bcat(f)
    return [l,4*l+sum(q[p,i]>0 for p in ps),4*l+rq,4*l+b,4*l+bucket(*mass(a,2)),4*l+bucket(*mass(p,1)),4*l+bucket(*mass(a,1)),4*l+c,16*l+4*b+c,4*l+bucket(*mass(residual(v,m[1:]+m[:1],f),2)),4*l+bucket(*mass(residual(v,ml,f),2))]
def turn_fixtures():
    n=0
    for row in product((-1,0,1),repeat=8):
        v=list(row[:4]);m=list(row[4:])
        for aff in (False,True):
            b,a,ok=project(v[:2],m[:2],aff)
            f=(b,a,ok);r=residual(v[:2],m[:2],f);d=math.lcm(a.denominator,b.denominator)
            assert all(Fraction(r[i],d)+a+b*m[i]==v[i] for i in range(2))
            if ok:
                assert sum(x*y for x,y in zip(r,m[:2]))==0
                if aff:assert sum(r)==0
            else:assert f==(Fraction(1),Fraction(0),False)
            f2=project([3*x for x in v[:2]],[3*x for x in m[:2]],aff)
            assert (b*1,a*3,ok)==f2
            rr=residual(v[2:],m[2:],f);rr2=residual([3*x for x in v[2:]],[3*x for x in m[2:]],f2)
            for p in (1,2):assert bucket(*mass(rr,p))==bucket(*mass(rr2,p))
        n+=1
    return n
def run(roots):
    ts,d,trim=read(roots);stamp=lambda y,m=1:int(dt.datetime(y,m,1,tzinfo=dt.timezone.utc).timestamp())
    q=np.zeros(d.shape[:2],dtype=object)
    t=np.zeros((4,len(ts),2),dtype=object)
    for g in range(4):
        for i in range(len(ts)):
            t[g,i]=[d[g,i,0]*d[g,i,4],d[g,i,4]]
            if i:
                q[g,i]=ret(d[g,i,0]/d[g,i-1,0]-1)
                assert (q[g,i]>0)==(d[g,i,0]>d[g,i-1,0])
    s=np.array([share(list(t[:,i,0])) for i in range(len(ts))],dtype=object).T
    h=np.array([sum(v*v for v in s[:,i]) for i in range(len(ts))],dtype=object)
    ix=np.arange(32,len(ts)-1);T=ts[ix+1];tr=T<stamp(2018,7)
    Y=(d[:,ix+1,0]>d[:,ix,0]).astype(int)
    X=np.array([[scores(q,t,s,h,i,g) for i in ix] for g in range(4)])
    assert np.all((X>=0)&(X<np.array(SIZES))) and tr.sum()==148
    pre=0
    for g in range(4):
        for j,i in enumerate(ix[::31]):
            assert list(X[g,j*31])==scores(q[:,:i+1],t[:,:i+1],s[:,:i+1],h[:i+1],i,g);pre+=1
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
                    r.update(vsLAST=cmp(m,Q["LAST"]),vsCOUNT=cmp(m,Q["COUNT"]),support=int(ns[cells].sum()),oracle=float(best.sum()),oracleSupported=ceiling,vsResQ=cmp(m,Q["RES-Q"]),vsBETA=cmp(m,Q["BETA-Q"]),vsAFF=cmp(m,Q["AFF-Q"]),vsROT=cmp(m,Q["ROT"]),vsLag=cmp(m,Q["LAG7"]),distinctRESQ=int((cells!=x[te,2]).sum()))
                results.append(r)
            output.append(dict(asset=asset,lo=lo,hi=hi,n=n,results=results))
    return dict(train=int(tr.sum()),fixtures=turn_fixtures(),prefix=pre,hashes=HASHES,trim=trim,windows=output,npVersion=np.__version__,python=sys.version.split()[0])
if __name__=="__main__":print(json.dumps(run(sys.argv[1:]),sort_keys=True,indent=2))


"""Peer net/gross exact-rational coherence; causal closed-day data."""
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


NAMES=['LAST','PEER-SIGN','COUNT','RANGE-POS','BODY-POS','CENTRAL','ECOUNT','COH5','NETCOMP5','ROT-TIME5','LAG5','ABS-COH','JOINT']
SIZES=[2,4,8,26,26,26,14,10,10,10,10,6,56]
def rank(x):
    w=[2+2*sum(v<z for v in x)+sum(v==z for v in x)-1 for z in x]
    assert sum(w)==12 and all(2<=v<=6 for v in w);return w
def pos(c,l,h):
    return (2*c-h-l)/(h-l) if h>l else Fraction((c>h)-(c<h))
def vals(d,i,h):
    c=d[h,i,0];p=[d[h,j,0] for j in range(i-7,i)];hi=max(p);lo=min(p)
    return (pos(c,lo,hi),pos(c,d[h,i,2],d[h,i,1]),c/hi-1,c/lo-1)
def token(s,w):return sum(u*v for u,v in zip(s,w))
def degree(h):
    return [sum(int(a[i]==a[j]) for a in h for j in range(3) if j!=i) for i in range(3)]
def graph(d,i,ps):
    hist=[[int(d[k,j,0]>d[k,j-1,0]) for k in ps] for j in range(i-7,i)]
    return degree(hist)
def majority(s,deg,mode):
    optimum=(max if mode else min)(deg)
    vals=[v for v,k in zip(s,deg) if k==optimum]
    return int(2*sum(vals)>len(vals))
def lead(h):
    x=[sum(int(h[k][i]==h[k+1][j])-int(h[k][j]==h[k+1][i]) for k in range(len(h)-1) for j in range(3) if j!=i) for i in range(3)]
    assert sum(x)==0
    return x
def lead_graph(d,i,ps):
    return lead([[int(d[k,j,0]>d[k,j-1,0]) for k in ps] for j in range(i-8,i)])
def returns(d,i,ps):
    return [d[h,i,0]/d[h,i-1,0]-1 for h in ps]
def bin5(r):
    n=sum(r);g=sum(map(abs,r))
    if n==0:return 2
    if 2*n < -g:return 0
    if n<0:return 1
    if 2*n>g:return 4
    return 3
def sgn(v):return int(v>0)-int(v<0)
def cmp3(a,b):return 2 if a>b else 0 if a<b else 1
def ex(z):
    u=d=ui=uj=di=dj=mi=ma=0
    for j in range(1,len(z)):
        a,b=z[j]-z[mi],z[ma]-z[j]
        if a>u or (a==u and a>0 and (mi,j)<(ui,uj)):u,ui,uj=a,mi,j
        if b>d or (b==d and b>0 and (ma,j)<(di,dj)):d,di,dj=b,ma,j
        if z[j]<z[mi]:mi=j
        if z[j]>z[ma]:ma=j
    return u,d,ui,uj,di,dj
def brute(z):
    u=d=ui=uj=di=dj=0
    for i in range(len(z)):
        for j in range(i+1,len(z)):
            x=z[j]-z[i]
            if x>u:u,ui,uj=x,i,j
            if -x>d:d,di,dj=-x,i,j
    return u,d,ui,uj,di,dj
def e(z):
    u,d,*_=ex(z);return cmp3(u,d)
def excursions(d,i,ps,mode):
    out=[]
    for h in ps:
        z=list(d[h,i-8:i+1,0])
        if mode=="rot":z=z[3:]+z[:3]
        u,b,*_=ex(z);den=u+b
        out.append((z[-1]-z[0] if mode=="net" else u-b)/den if den else Fraction(0))
    return out
def feat(d,i,g):
    ps=[h for h in range(4) if h!=g];l=int(d[g,i,0]>d[g,i-1,0]);s=[int(d[h,i,0]>d[h,i-1,0]) for h in ps];c=sum(s)
    a=[vals(d,i,h) for h in ps];w,b=[rank([v[k] for v in a]) for k in range(2)]
    central=rank(graph(d,i,ps))
    r=excursions(d,i,ps,"exc");z=bin5(r);cnt=sum(sgn(x) for x in r)+3
    coh=0 if sum(r)==0 else 2 if z in (0,4) else 1
    return (l,c,4*l+c,13*l+token(s,w),13*l+token(s,b),13*l+token(s,central),7*l+cnt,5*l+z,5*l+bin5(excursions(d,i,ps,"net")),5*l+bin5(excursions(d,i,ps,"rot")),5*l+bin5(excursions(d,i-7,ps,"exc")),3*l+coh,28*l+7*c+cnt)
def run(roots):
    ts,d,trim=read(roots);stamp=lambda y,m=1:int(dt.datetime(y,m,1,tzinfo=dt.timezone.utc).timestamp())
    ix=np.arange(32,len(ts)-1);T=ts[ix+1];tr=T<stamp(2018,7);Y=(d[:,ix+1,0]>d[:,ix,0]).astype(int)
    fixtures=0;support=set()
    for l in range(1,5):
        for h in range(l,6):
            for c in range(1,7):
                assert pos(Fraction(c),Fraction(l),Fraction(h))==pos(Fraction(9*c),Fraction(9*l),Fraction(9*h))
                fixtures+=1
    assert pos(Fraction(2),Fraction(2),Fraction(2))==0 and pos(Fraction(3),Fraction(2),Fraction(2))==1 and pos(Fraction(1),Fraction(2),Fraction(2))==-1
    for x in product(range(3),repeat=3):
        w=rank(x);assert rank([9*v+2 for v in x])==w
        assert rank([-v for v in x])==[8-v for v in w]
        for s in product(range(2),repeat=3):
            a=token(s,w);assert 0<=a<=12 and token(s,[8-v for v in w])==8*sum(s)-a
            assert token(s[::-1],w[::-1])==a
            support.add(a);fixtures+=1

    bin_support=set();diff_count=0
    for r in product(range(-4,5),repeat=3):
        z=bin5(r);bin_support.add(z)
        assert bin5([-v for v in r])==4-z
        assert bin5([3*v for v in r])==z
        assert bin5(r[::-1])==z
        rr=[sgn(x)*abs(y) for x,y in zip(r,r[1:]+r[:1])]
        diff_count+=int(bin5(rr)!=z);fixtures+=1
    assert bin_support==set(range(5)) and diff_count>0
    for z in product(range(3),repeat=9):
        a=ex(z);assert a==brute(z) and a==ex([v+100 for v in z]);b=ex(z[::-1]);assert b[:2]==a[:2][::-1] and e([-v for v in z])==2-e(z)
        fixtures+=1
    out=[];prefix=0
    for g,asset in enumerate(["BTC","ETH","XRP","LTC"]):
        K=np.array([feat(d,i,g) for i in ix]);y=Y[g]
        for i in ix[::31]:assert feat(d,i,g)==feat(d[:,:i+1],i,g);prefix+=1
        assert np.all(K>=0) and all(np.max(K[:,j])<k for j,k in enumerate(SIZES))
        pred=np.stack([(fit(K[tr,j],y[tr],k)[K[:,j]]>.5).astype(int) for j,k in enumerate(SIZES)])
        for j,(lo,hi) in enumerate([(2019,2020),(2020,2022)]):
            te=(T>=stamp(lo))&(T<stamp(hi));y2=y[te];a=K[te];n=len(y2);ok=(pred[:,te]==y2).astype(int)
            rng=np.random.default_rng(20261229+g*2+j);bi=((rng.integers(0,n,size=(1000,math.ceil(n/30)))[:,:,None]+np.arange(30))%n).reshape(1000,-1)[:,:n]
            qy=y2[bi];n0=(qy==0).sum(axis=1);n1=(qy==1).sum(axis=1);assert min(n0)>0 and min(n1)>0
            def cmp(a,b):
                diff=ok[a]-ok[b];v=diff[bi];bt=.5*((v*(qy==0)).sum(axis=1)/n0+(v*(qy==1)).sum(axis=1)/n1)
                return dict(delta=float(BA(diff,y2)),lower=float(np.sort(bt)[50]),repairs=int((diff==1).sum()),harms=int((diff==-1).sum()),flips=int((diff!=0).sum()))
            res=[dict(name=name,ba=float(BA(ok[j],y2)),vsLAST=cmp(j,0),vsPEER=cmp(j,1),vsCOUNT=cmp(j,2),vsRANGE=cmp(j,3),vsBODY=cmp(j,4),vsCENTRAL=cmp(j,5),vsECOUNT=cmp(j,6),vsCOH=cmp(j,7),vsNETCOMP=cmp(j,8),vsROT=cmp(j,9),vsLAG=cmp(j,10)) for j,name in enumerate(NAMES)]
            out.append(dict(asset=asset,lo=lo,hi=hi,n=n,results=res,diag=dict(cohDiff=[int(((a[:,7]%5)!=(a[:,t]%5)).sum()) for t in (8,9,10)],states=[int((a[:,7]%5==j).sum()) for j in range(5)],distinct=len(set(tuple(v) for v in pred[:,te])),unseen=[int(sum(v not in set(K[tr,j]) for v in a[:,j])) for j in range(len(NAMES))],trainDistinct=[len(set(K[tr,j])) for j in range(len(NAMES))])))
    return dict(train=int(tr.sum()),fixtures=fixtures,prefix=prefix,support=sorted(support),binSupport=sorted(bin_support),rotNonEqual=diff_count,hashes=HASHES,trim=trim,windows=out)
if __name__=="__main__":print(json.dumps(run(sys.argv[1:]),sort_keys=True,indent=2))

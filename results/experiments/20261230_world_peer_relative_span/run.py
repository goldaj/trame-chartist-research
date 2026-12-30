"""Peer relative volume rank and conditional activity; causal closed-day data."""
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


NAMES=['LAST','PEER-SIGN','COUNT','RANGE-POS','BODY-POS','CENTRAL','TIME','OLD','ROT','LAG','DISP','MAX','JOINT','DURATION','SHORT','DUR-ROT','DUR-LAG','DUR-MAX','DUR-JOINT','VOL-RANK','VOL-INVERSE','VOL-ROT','VOL-LAG','VOL-MAX','VOL-JOINT','ACTIVE-BODY','ACTIVE-COUNT','ACTIVE-LAG']
SIZES=[2,4,8,26,26,26,26,26,26,26,24,4,16,26,26,26,26,4,16,26,26,26,26,4,16,52,16,52]
NAMES += ["PEER-GAP-RANK","PEER-BODY-RANK","PEER-RETURN-RANK","PEER-GAP-SHARE","PEER-GAP-INV","PEER-GAP-ROT","PEER-GAP-LAG","PEER-GAP-MAX","PEER-GAP-JOINT","PEER-SHARE-LAG"]
SIZES += [26,26,26,26,26,26,26,4,16,26]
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
def endtime(z):
    u,d,ui,uj,di,dj=ex(z)
    return 4 if u==d else uj if u>d else dj
def duration(z):
    u,d,ui,uj,di,dj=ex(z)
    return 0 if u==d else uj-ui if u>d else dj-di
def durations(d,i,ps):
    return [duration(list(d[h,i-8:i+1,0])) for h in ps]
def times(d,i,ps):
    return [endtime(list(d[h,i-8:i+1,0])) for h in ps]
def vote_max(s,tt):
    v=[b for b,t in zip(s,tt) if t==max(tt)]
    return int(2*sum(v)>len(v))
def vrank(d,h,i):
    v=d[h,i,4]; hist=d[h,i-7:i,4]
    return sum(2*int(x<v)+int(x==v) for x in hist)
def gb(d,h,i):
    c,o,p=d[h,i,0],d[h,i,3],d[h,i-1,0];g=o-p;b=c-o
    assert g+b==c-p
    den=abs(g)+abs(b)
    return abs(g)/p,abs(b)/p,abs(c-p)/p,abs(g)/den if den else Fraction(0)
def feat(d,i,g):
    ps=[h for h in range(4) if h!=g];l=int(d[g,i,0]>d[g,i-1,0]);s=[int(d[h,i,0]>d[h,i-1,0]) for h in ps];c=sum(s)
    a=[vals(d,i,h) for h in ps];w,b=[rank([v[k] for v in a]) for k in range(2)]
    central=rank(graph(d,i,ps));tt=times(d,i,ps);wt=rank(tt);wl=rank(times(d,i-7,ps))
    diam=max(tt)-min(tt);disp=0 if diam==0 else 1 if diam<=3 else 2
    m=vote_max(s,tt); lengths=durations(d,i,ps); wd=rank(lengths); wdl=rank(durations(d,i-7,ps)); md=vote_max(s,lengths)
    vv=[vrank(d,h,i) for h in ps];wv=rank(vv);wvl=rank([vrank(d,h,i-7) for h in ps]);vm=vote_max(s,vv)
    active=int(vrank(d,g,i)>=7); lagactive=int(vrank(d,g,i-7)>=7)
    gg=[gb(d,h,i) for h in ps]; wg,wb,wr,ws=[rank([v[k] for v in gg]) for k in range(4)]; wl2=rank([gb(d,h,i-7)[0] for h in ps]); wsl=rank([gb(d,h,i-7)[3] for h in ps]); gm=vote_max(s,[v[0] for v in gg])
    return (l,c,4*l+c,13*l+token(s,w),13*l+token(s,b),13*l+token(s,central),13*l+token(s,wt),13*l+token(s,[8-v for v in wt]),13*l+token(s,wt[1:]+wt[:1]),13*l+token(s,wl),12*l+3*c+disp,2*l+m,8*l+2*c+m,13*l+token(s,wd),13*l+token(s,[8-v for v in wd]),13*l+token(s,wd[1:]+wd[:1]),13*l+token(s,wdl),2*l+md,8*l+2*c+md,13*l+token(s,wv),13*l+token(s,[8-v for v in wv]),13*l+token(s,wv[1:]+wv[:1]),13*l+token(s,wvl),2*l+vm,8*l+2*c+vm,26*active+13*l+token(s,b),8*active+4*l+c,26*lagactive+13*l+token(s,b),13*l+token(s,wg),13*l+token(s,wb),13*l+token(s,wr),13*l+token(s,ws),13*l+token(s,[8-v for v in wg]),13*l+token(s,wg[1:]+wg[:1]),13*l+token(s,wl2),2*l+gm,8*l+2*c+gm,13*l+token(s,wsl))
parent_feat=feat
NAMES += ["G-SUM","B-SUM","GB-JOINT","OPPOSE-COUNT","AGREE-COUNT","OPPOSE-VOTE","AGREE-VOTE","OPPOSE-ROT","OPPOSE-LAG","AGREE-LAG"]
SIZES += [14,14,98,8,8,26,26,26,26,26]
def signed(d,i,h):
    c,o,p=d[h,i,0],d[h,i,3],d[h,i-1,0]
    return sgn(o-p),sgn(c-o)
def masks(gb):
    return [int(g*b<0) for g,b in gb],[int(g*b>0) for g,b in gb]
def ext(l,s,gb,gl):
    so,sa=masks(gb);lo,la=masks(gl)
    g=sum(a for a,b in gb)+3;b=sum(b for a,b in gb)+3
    r=rank(so);a=rank(sa)
    return (7*l+g,7*l+b,49*l+7*g+b,4*l+sum(so),4*l+sum(sa),13*l+token(s,r),13*l+token(s,a),13*l+token(s,r[1:]+r[:1]),13*l+token(s,rank(lo)),13*l+token(s,rank(la)))
def feat(d,i,g):
    ps=[h for h in range(4) if h!=g];l=int(d[g,i,0]>d[g,i-1,0]);s=[int(d[h,i,0]>d[h,i-1,0]) for h in ps]
    gb=[signed(d,i,h) for h in ps];gl=[signed(d,i-7,h) for h in ps]
    return parent_feat(d,i,g)+ext(l,s,gb,gl)

# Target-specific past peer reliability. Only directions at indices <= i are read.
RELIABILITY_NAMES=[f"REL{w}-{mode}" for w in (7,21) for mode in ("FORWARD","SAME","ROT","LAG7")]
def reliability(peer,target,indices,lead):
    counts=[0,0];good=[0,0]
    for j in indices:
        y=int(target[j+lead]);counts[y]+=1;good[y]+=int(peer[j]==y)
    return (Fraction(good[0]+1,counts[0]+2)+Fraction(good[1]+1,counts[1]+2))/2
def reliability_features(sign,i,g):
    ps=[h for h in range(4) if h!=g];l=int(sign[g,i]);s=[int(sign[h,i]) for h in ps];out=[]
    for w in (7,21):
        a=list(range(i-w,i));b=list(range(i-7-w,i-7));assert min(b)>=1 and max(a)+1==i
        f=rank([reliability(sign[h],sign[g],a,1) for h in ps])
        same=rank([reliability(sign[h],sign[g],a,0) for h in ps])
        lag=rank([reliability(sign[h],sign[g],b,1) for h in ps])
        out+= [13*l+token(s,z) for z in (f,same,f[1:]+f[:1],lag)]
    return tuple(out)

RES_NAMES=["RES-RANK","RES-INVERSE","RES-ROT","RES-LAG7","DIS-RANK","DIS-ROT","DIS-LAG7","DIS-MAX"]
RES_SIZES=[26,26,26,26,26,26,26,4]
def residence(v):
    assert len(v)==7
    a=v[-1];n=0
    for z in reversed(v):
        if z!=a:break
        n+=1
    return n,n if a==0 else 0
def res_features(sign,i,g):
    ps=[h for h in range(4) if h!=g];l=int(sign[g,i]);s=[int(sign[h,i]) for h in ps]
    def counts(k):
        assert k-6>=1
        return [residence([int(sign[h,j]==sign[g,j]) for j in range(k-6,k+1)]) for h in ps]
    m=counts(i);lag=counts(i-7);a=rank([v[0] for v in m]);b=rank([v[1] for v in m]);p=rank([v[0] for v in lag]);q=rank([v[1] for v in lag])
    v=[x[1] for x in m];dm=vote_max(s,v) if max(v)>0 else 0
    return (13*l+token(s,a),13*l+token(s,[8-z for z in a]),13*l+token(s,a[1:]+a[:1]),13*l+token(s,p),13*l+token(s,b),13*l+token(s,b[1:]+b[:1]),13*l+token(s,q),2*l+dm)
def res_fixtures():
    n=0
    for v in product(range(2),repeat=7):
        a,b=residence(v);assert a==7-max([i+1 for i in range(6) if v[i]!=v[-1]] or [0]);assert b==(a if v[-1]==0 else 0);assert residence([1-x for x in v])[0]==a;n+=1
    for a in product(range(3),repeat=3):
        for s in product(range(2),repeat=3):
            w=rank(a);assert token(s,w)==token(s[::-1],rank(a[::-1]));n+=1
    return n

DIS_NAMES=["REL-POS","REL-POS-LAG7","NEAR","FAR","NEAR-ROT","NEAR-LAG7","REL-MEAN","REL-MEDIAN"]
DIS_SIZES=[14,14,26,26,26,26,6,6]
def dis_core(t,p,s):
    position=2*sum(v<t for v in p)+sum(v==t for v in p)
    dist=[abs(v-t) for v in p];near=rank([-v for v in dist]);far=rank(dist)
    return position,near,far,cmp3(t,sum(p)/3),cmp3(t,sorted(p)[1])
def dis_features(d,i,g):
    ps=[h for h in range(4) if h!=g];l=int(d[g,i,0]>d[g,i-1,0])
    t=returns(d,i,[g])[0];p=returns(d,i,ps);s=[int(v>0) for v in p];a,near,far,m,med=dis_core(t,p,s)
    t2=returns(d,i-7,[g])[0];p2=returns(d,i-7,ps);b,lag,_,_,_=dis_core(t2,p2,s)
    return (7*l+a,7*l+b,13*l+token(s,near),13*l+token(s,far),13*l+token(s,near[1:]+near[:1]),13*l+token(s,lag),3*l+m,3*l+med)
def dis_fixtures():
    n=0
    for z in product(range(-2,3),repeat=4):
        t,*p=map(Fraction,z);s=[int(v>0) for v in p];a,ne,fa,m,md=dis_core(t,p,s)
        assert 0<=a<=6 and all(x+y==8 for x,y in zip(ne,fa))
        assert dis_core(3*t+7,[3*v+7 for v in p],s)==(a,ne,fa,m,md)
        b,nn,ff,mm,mdd=dis_core(t,p[::-1],s[::-1])
        assert (b,nn[::-1],ff[::-1],mm,mdd)==(a,ne,fa,m,md) and token(s,ne)==token(s[::-1],nn)
        assert dis_core(-t,[-v for v in p],s)[0]==6-a
        n+=1
    return n

OWN_NAMES=[f"OWN{w}-{mode}" for w in (7,21) for mode in ("CENTER-COUNT","EXTREME-RANK","ROT","LAG7")]
OWN_SIZES=[8,26,26,26]*2
def own_percentile(current,past):
    return sum(2*int(v<current)+int(v==current) for v in past)
def own_features(ret,i,g):
    ps=[h for h in range(4) if h!=g];l=int(ret[g,i]>0);s=[int(ret[h,i]>0) for h in ps];out=[]
    for w in (7,21):
        a=[own_percentile(ret[h,i],ret[h,i-w:i]) for h in ps]
        b=[own_percentile(ret[h,i-7],ret[h,i-7-w:i-7]) for h in ps]
        wt=rank([abs(v-w) for v in a]);lag=rank([abs(v-w) for v in b])
        out += [4*l+sum(x>w for x in a),13*l+token(s,wt),13*l+token(s,wt[1:]+wt[:1]),13*l+token(s,lag)]
    return tuple(out)
def own_fixture():
    n=0
    for p in product(range(-1,2),repeat=7):
        for x in range(-1,2):
            a=own_percentile(x,p)
            assert 0<=a<=14 and own_percentile(3*x+2,[3*v+2 for v in p])==a
            assert own_percentile(-x,[-v for v in p])==14-a
            assert own_percentile(x,p[::-1])==a
            n+=1
    return n


WICK_NAMES=["WICK-RANK","WICK-ABS","WICK-TOTAL","WICK-ROT","WICK-LAG7","WICK-POS-COUNT","WICK-OPPOSITION","WICK-OWN"]
WICK_SIZES=[26,26,26,26,26,8,8,24]
def wick(c,h,l,o):
    assert l<=min(o,c)<=max(o,c)<=h
    if h==l:return Fraction(0),Fraction(0)
    lo=min(o,c)-l;up=h-max(o,c)
    return Fraction(lo-up)/Fraction(h-l),Fraction(lo+up)/Fraction(h-l)
def wick_feat(d,i,g):
    ps=[h for h in range(4) if h!=g];l=int(d[g,i,0]>d[g,i-1,0])
    r=[d[h,i,0]-d[h,i-1,0] for h in ps];s=[int(v>0) for v in r]
    p=[wick(*d[h,i,:4]) for h in ps];w=[a for a,b in p];t=[b for a,b in p]
    ranks=rank(w);lag=rank([wick(*d[h,i-7,:4])[0] for h in ps])
    own=cmp3(wick(*d[g,i,:4])[0],0)
    return tuple([13*l+token(s,z) for z in (ranks,rank([abs(v) for v in w]),rank(t),ranks[1:]+ranks[:1],lag)]+[4*l+sum(v>0 for v in w),4*l+sum(v*z<0 for v,z in zip(w,r)),12*l+4*own+sum(s)])
def wick_fixtures():
    n=0
    for l in range(1,8):
        for h in range(l,8):
            for o in range(l,h+1):
                for c in range(l,h+1):
                    w,t=wick(c,h,l,o)
                    assert abs(w)<=t<=1 and wick(o,h,l,c)==(w,t)
                    assert wick(3*c+7,3*h+7,3*l+7,3*o+7)==(w,t)
                    assert wick(-c,-l,-h,-o)==(-w,t)
                    assert w==(pos(Fraction(o),l,h)+pos(Fraction(c),l,h))/2
                    n+=1
    return n

SPAN_NAMES=["SPAN-RANK","SPAN-ROT","SPAN-LAG7","SPAN-OWN-RANK","SPAN-OWN-ROT","SPAN-OWN-LAG7","SPAN-HIGH-COUNT","SPAN-HIGH-JOINT"]
SPAN_SIZES=[26,26,26,26,26,26,8,32]
def span(c,h,l,o):
    assert o>0 and l<=min(o,c)<=max(o,c)<=h
    return (h-l)/o
def spanfeat(S,R,i,g):
    ps=[h for h in range(4) if h!=g];l=int(R[g,i]>0);s=[int(R[h,i]>0) for h in ps]
    a=[S[h,i] for h in ps];b=[S[h,i-7] for h in ps]
    u=[own_percentile(S[h,i],S[h,i-7:i]) for h in ps]
    v=[own_percentile(S[h,i-7],S[h,i-14:i-7]) for h in ps]
    w=rank(a);z=rank(u);high=[int(x>7) for x in u]
    return tuple([13*l+token(s,k) for k in (w,w[1:]+w[:1],rank(b),z,z[1:]+z[:1],rank(v))]+[4*l+sum(high),16*l+4*sum(high)+sum(x*y for x,y in zip(high,s))])
def span_fixtures():
    n=0
    for l in range(1,6):
        for h in range(l,6):
            for o in range(l,h+1):
                for c in range(l,h+1):
                    x=span(Fraction(c),Fraction(h),Fraction(l),Fraction(o))
                    assert x>=0 and x==span(Fraction(3*c),Fraction(3*h),Fraction(3*l),Fraction(3*o))
                    n+=1
    for a in product(range(3),repeat=7):
        for c in range(3):
            u=own_percentile(c,a)
            assert 0<=u<=14 and own_percentile(3*c+7,[3*v+7 for v in a])==u
            n+=1
    return n

def run(roots):
    ts,d,trim=read(roots);stamp=lambda y,m=1:int(dt.datetime(y,m,1,tzinfo=dt.timezone.utc).timestamp())
    ix=np.arange(32,len(ts)-1);T=ts[ix+1];tr=T<stamp(2018,7);Y=(d[:,ix+1,0]>d[:,ix,0]).astype(int)
    fixtures=0;rotDiff=0
    for z in product(range(-1,2),repeat=6):
        gb=list(zip(z[:3],z[3:]));o,a=masks(gb)
        assert all(x+y<=1 for x,y in zip(o,a))
        for s in product(range(2),repeat=3):
            v=ext(0,s,gb,gb);w=ext(0,s[::-1],gb[::-1],gb[::-1])
            assert all(0<=x<k for x,k in zip(v,SIZES[38:]))
            assert v[:7]==w[:7] and v[8:]==v[5:7]
            assert v[:7]==ext(0,s,[(-g,-b) for g,b in gb],[(-g,-b) for g,b in gb])[:7] or (v[3:7]==ext(0,s,[(-g,-b) for g,b in gb],[(-g,-b) for g,b in gb])[3:7])
            rotDiff+=int(v[5]!=v[7]);fixtures+=1
    assert rotDiff>0
    for p,o,c in product(range(1,9),repeat=3):
        a=np.array([[[Fraction(p),Fraction(p),Fraction(p),Fraction(p),Fraction(1)],[Fraction(c),Fraction(max(o,c)),Fraction(min(o,c)),Fraction(o),Fraction(1)]]],dtype=object)
        assert signed(a,1,0)==signed(a*3,1,0);fixtures+=1
    out=[];prefix=0
    sign=np.zeros(d.shape[:2],dtype=int);sign[:,1:]=(d[:,1:,0]>d[:,:-1,0]).astype(int)
    relfixtures=0
    for p,y in product(product(range(2),repeat=4),repeat=2):
        vv=reliability(p,y,range(1,4),0)
        manual=sum(Fraction(sum(int(p[j]==a) for j in range(1,4) if y[j]==a)+1,sum(int(y[j]==a) for j in range(1,4))+2) for a in range(2))/2
        assert vv==manual and vv==reliability([1-x for x in p],[1-x for x in y],range(1,4),0);relfixtures+=1
    for a in product(range(3),repeat=3):
        f=rank(a);assert f[::-1]==rank(a[::-1]);relfixtures+=1
    relprefix=0;resprefix=0;resfix=res_fixtures();disprefix=0;disfix=dis_fixtures()
    ownfix=own_fixture();ownprefix=0;wickfix=wick_fixtures();wickprefix=0;spanFix=span_fixtures();spanPrefix=0
    RET=np.zeros(d.shape[:2],dtype=object);RET[:,1:]=d[:,1:,0]/d[:,:-1,0]-1
    SPAN=(d[:,:,1]-d[:,:,2])/d[:,:,3]
    for g,asset in enumerate(["BTC","ETH","XRP","LTC"]):
        K=np.array([feat(d,i,g) for i in ix]);y=Y[g]
        for i in ix[::31]:assert feat(d,i,g)==feat(d[:,:i+1],i,g);prefix+=1
        assert np.all(K>=0) and all(np.max(K[:,j])<k for j,k in enumerate(SIZES))
        pred=np.stack([(fit(K[tr,j],y[tr],k)[K[:,j]]>.5).astype(int) for j,k in enumerate(SIZES)])

        RC=np.array([reliability_features(sign,i,g) for i in ix]);assert np.all((RC>=0)&(RC<26))
        for i,k in zip(ix[::31],RC[::31]):
            assert tuple(k)==reliability_features(sign[:,:i+1],i,g);relprefix+=1
        relpred=np.stack([(fit(RC[tr,j],y[tr],26)[RC[:,j]]>.5).astype(int) for j in range(8)])
        ZC=np.array([res_features(sign,i,g) for i in ix]);assert np.all(ZC>=0) and all(np.max(ZC[:,k])<size for k,size in enumerate(RES_SIZES))
        for i,k in zip(ix[::31],ZC[::31]):
            assert tuple(k)==res_features(sign[:,:i+1],i,g);resprefix+=1
        zpred=np.stack([(fit(ZC[tr,k],y[tr],size)[ZC[:,k]]>.5).astype(int) for k,size in enumerate(RES_SIZES)])
        DC=np.array([dis_features(d,i,g) for i in ix]);assert np.all(DC>=0) and all(DC[:,k].max()<size for k,size in enumerate(DIS_SIZES))
        for i,k in zip(ix[::31],DC[::31]):
            assert tuple(k)==dis_features(d[:,:i+1],i,g);disprefix+=1
        dpred=np.stack([(fit(DC[tr,k],y[tr],size)[DC[:,k]]>.5).astype(int) for k,size in enumerate(DIS_SIZES)])
        OC=np.array([own_features(RET,i,g) for i in ix]);assert np.all(OC>=0) and all(OC[:,k].max()<size for k,size in enumerate(OWN_SIZES))
        for i,k in zip(ix[::31],OC[::31]):
            assert tuple(k)==own_features(RET[:,:i+1],i,g);ownprefix+=1
        opred=np.stack([(fit(OC[tr,k],y[tr],size)[OC[:,k]]>.5).astype(int) for k,size in enumerate(OWN_SIZES)])
        WC=np.array([wick_feat(d,i,g) for i in ix]);assert np.all(WC>=0) and all(WC[:,k].max()<size for k,size in enumerate(WICK_SIZES))
        for i,k in zip(ix[::31],WC[::31]):
            assert tuple(k)==wick_feat(d[:,:i+1],i,g);wickprefix+=1
        wpred=np.stack([(fit(WC[tr,k],y[tr],size)[WC[:,k]]>.5).astype(int) for k,size in enumerate(WICK_SIZES)])
        SC=np.array([spanfeat(SPAN,RET,i,g) for i in ix]);assert np.all(SC>=0) and all(SC[:,k].max()<size for k,size in enumerate(SPAN_SIZES))
        for i,k in zip(ix[::31],SC[::31]):
            assert tuple(k)==spanfeat(SPAN[:,:i+1],RET[:,:i+1],i,g);spanPrefix+=1
        spred=np.stack([(fit(SC[tr,k],y[tr],size)[SC[:,k]]>.5).astype(int) for k,size in enumerate(SPAN_SIZES)])
        cal=(T>=stamp(2018,7))&(T<stamp(2019))
        ids=[];seen=set()
        for k in range(len(NAMES)):
            sig=pred[k,tr|cal].tobytes()
            if sig not in seen:seen.add(sig);ids.append(k)
        cw=tr.sum()/(2*np.bincount(y[tr],minlength=2))
        states={"GLOBAL":np.zeros(len(T),dtype=int),"SIDE":K[:,0],"COUNT":K[:,2],"ACTIVE":K[:,26]//8,"ACT-COUNT":K[:,26],"ACT-COUNT-LAG7":np.concatenate((K[:7,26],K[:-7,26]))}
        # Lag context is used only from CAL onward, all >=7.
        pc=pred[ids][:,cal].T;yc=y[cal]
        best=int(np.argmin(((pc!=yc[:,None])*cw[yc,None]).sum(axis=0)))
        def vote(p,w):
            score=float(np.dot(2*p-1,w))
            return int(p[0]) if abs(score)<1e-12 else int(score>0)
        def select(pc,yc,sc,pt,yt,st,lag,mode):
            # One independent CAL warm start per MONITOR block; no feedback across absent periods.
            k=16;assert np.all((0<=sc)&(sc<k)) and np.all((0<=st)&(st<k))
            L=np.zeros(len(ids));n=0.;LS=np.zeros((k,len(ids)));ns=np.zeros(k)
            def update(p,label,s):
                nonlocal n
                loss=cw[label]*(p!=label)
                L[:]=.97*L+loss;n=.97*n+1
                LS[s]=.97*LS[s]+loss;ns[s]=.97*ns[s]+1
            for p,label,s in zip(pc,yc,sc):update(p,label,s)
            result=[]
            for t,p in enumerate(pt):
                i=t-1-lag
                if i>=0:update(pt[i],yt[i],st[i])
                s=st[t];risk=L/max(n,1.)
                if mode!="GLOBAL" and ns[s]>0:
                    w=ns[s]/(ns[s]+30)
                    risk=(1-w)*risk+w*LS[s]/ns[s]
                result.append(vote(p,np.exp(-16*(risk-risk.min()))))
            return np.array(result,dtype=int)

        for j,(lo,hi) in enumerate([(2019,2020),(2020,2022)]):
            te=(T>=stamp(lo))&(T<stamp(hi));y2=y[te];a=K[te];n=len(y2);ok=(pred[:,te]==y2).astype(int)
            rng=np.random.default_rng(20261229+g*2+j);bi=((rng.integers(0,n,size=(1000,math.ceil(n/30)))[:,:,None]+np.arange(30))%n).reshape(1000,-1)[:,:n]
            qy=y2[bi];n0=(qy==0).sum(axis=1);n1=(qy==1).sum(axis=1);assert min(n0)>0 and min(n1)>0
            def bd(v):
                w=v[bi];bt=.5*((w*(qy==0)).sum(axis=1)/n0+(w*(qy==1)).sum(axis=1)/n1)
                return float(np.sort(bt)[50])
            def cmp(a,b):
                diff=ok[a]-ok[b]
                return dict(delta=float(BA(diff,y2)),lower=bd(diff),repairs=int((diff==1).sum()),harms=int((diff==-1).sum()),byClass=[dict(R=int(((diff==1)&(y2==a)).sum()),D=int(((diff==-1)&(y2==a)).sum())) for a in range(2)])
            res=[dict(name=name,ba=float(BA(ok[j],y2))) for j,name in enumerate(NAMES[:38])]
            res += [dict(name=NAMES[j],ba=float(BA(ok[j],y2)),absoluteLower=bd(ok[j]),vsLAST=cmp(j,0),vsCOUNT=cmp(j,2),vsBODY=cmp(j,4),vsVOL=cmp(j,19),vsGAPLAG=cmp(j,34),unseen=int(sum(v not in set(K[tr,j]) for v in a[:,j]))) for j in range(38,len(NAMES))]

            pt=pred[ids][:,te].T
            variants=[("EQUAL",np.array([vote(p,np.ones(len(ids))) for p in pt],dtype=int)),("CAL-BEST",pt[:,best])]
            checks=0
            specs=[("GLOBAL","GLOBAL",0),("SIDE","SIDE",0),("CTX-COUNT","COUNT",0),("ACTIVE","ACTIVE",0),("ACT-COUNT","ACT-COUNT",0),("ACT-COUNT-DELAY7","ACT-COUNT",7),("ACT-COUNT-LAG7","ACT-COUNT-LAG7",0)]
            for name,key,lag in specs:
                sc=states[key][cal];st=states[key][te]
                v=select(pc,yc,sc,pt,y2,st,lag,key)
                for t in range(0,n,127):
                    yp=y2[:t+1].copy();yp[-1]=1-yp[-1]
                    b=select(pc,yc,sc,pt[:t+1],yp,st[:t+1],lag,key)
                    assert np.array_equal(v[:t+1],b)
                    checks+=1
                variants.append((name,v))
            allok=np.concatenate([ok,np.stack([(v==y2).astype(int) for name,v in variants])],axis=0)
            def compare(v,b):
                diff=v-b;return dict(delta=float(BA(diff,y2)),lower=bd(diff),repairs=int((diff==1).sum()),harms=int((diff==-1).sum()),byClass=[dict(R=int(((diff==1)&(y2==a)).sum()),D=int(((diff==-1)&(y2==a)).sum())) for a in range(2)])
            for k,(name,v) in enumerate(variants):
                m=(v==y2).astype(int)
                res.append(dict(name=name,ba=float(BA(m,y2)),absoluteLower=bd(m),vsLAST=compare(m,ok[0]),vsCOUNT=compare(m,ok[2]),vsBODY=compare(m,ok[4]),vsVOL=compare(m,ok[19]),vsGLOBAL=compare(m,allok[len(NAMES)+2]),vsGAPLAG=compare(m,ok[34])))

            newok=(relpred[:,te]==y2).astype(int)
            for k,name in enumerate(RELIABILITY_NAMES):
                m=newok[k];base=(k//4)*4
                row=dict(name=name,ba=float(BA(m,y2)),absoluteLower=bd(m),vsLAST=compare(m,ok[0]),vsCOUNT=compare(m,ok[2]),vsBODY=compare(m,ok[4]),vsVOL=compare(m,ok[19]),unseen=int((~np.isin(RC[te,k],np.unique(RC[tr,k]))).sum()),codeDiffForward=int((RC[te,k]!=RC[te,base]).sum()))
                if k%4==0:
                    row["vsSame"]=compare(m,newok[base+1]);row["vsRotate"]=compare(m,newok[base+2]);row["vsLag7"]=compare(m,newok[base+3])
                res.append(row)

            zok=(zpred[:,te]==y2).astype(int)
            for k,name in enumerate(RES_NAMES):
                m=zok[k];rot=2 if k<4 else 5;lag=3 if k<4 else 6
                res.append(dict(name=name,ba=float(BA(m,y2)),absoluteLower=bd(m),vsLAST=compare(m,ok[0]),vsCOUNT=compare(m,ok[2]),vsBODY=compare(m,ok[4]),vsVOL=compare(m,ok[19]),vsROT=compare(m,zok[rot]),vsLAG7=compare(m,zok[lag]),unseen=int((~np.isin(ZC[te,k],np.unique(ZC[tr,k]))).sum()),codeDiffReal=int((ZC[te,k]!=ZC[te,0 if k<4 else 4]).sum())))
            dok=(dpred[:,te]==y2).astype(int)
            for k,name in enumerate(DIS_NAMES):
                m=dok[k]
                res.append(dict(name=name,ba=float(BA(m,y2)),absoluteLower=bd(m),vsLAST=compare(m,ok[0]),vsCOUNT=compare(m,ok[2]),vsBODY=compare(m,ok[4]),vsVOL=compare(m,ok[19]),vsROT=compare(m,dok[4]),vsLAG7=compare(m,dok[5]),vsFAR=compare(m,dok[3]),vsPOSLAG=compare(m,dok[1]),unseen=int((~np.isin(DC[te,k],np.unique(DC[tr,k]))).sum())))
            ook=(opred[:,te]==y2).astype(int)
            for k,name in enumerate(OWN_NAMES):
                m=ook[k];rot=(k//4)*4+2;lag=rot+1
                res.append(dict(name=name,ba=float(BA(m,y2)),absoluteLower=bd(m),vsLAST=compare(m,ok[0]),vsCOUNT=compare(m,ok[2]),vsBODY=compare(m,ok[4]),vsVOL=compare(m,ok[19]),vsROT=compare(m,ook[rot]),vsLAG7=compare(m,ook[lag]),unseen=int((~np.isin(OC[te,k],np.unique(OC[tr,k]))).sum()),codeDiffRank=int((OC[te,k]!=OC[te,(k//4)*4+1]).sum()) if k%4 else None))
            wok=(wpred[:,te]==y2).astype(int)
            for k,name in enumerate(WICK_NAMES):
                m=wok[k]
                res.append(dict(name=name,ba=float(BA(m,y2)),absoluteLower=bd(m),vsLAST=compare(m,ok[0]),vsCOUNT=compare(m,ok[2]),vsBODY=compare(m,ok[4]),vsVOL=compare(m,ok[19]),vsTOTAL=compare(m,wok[2]),vsROT=compare(m,wok[3]),vsLAG7=compare(m,wok[4]),unseen=int((~np.isin(WC[te,k],np.unique(WC[tr,k]))).sum()),codeDiffRank=int((WC[te,k]!=WC[te,0]).sum()) if k<5 else None))
            sok=(spred[:,te]==y2).astype(int)
            for k,name in enumerate(SPAN_NAMES):
                m=sok[k];rot=1 if k<3 else 4;lag=2 if k<3 else 5
                res.append(dict(name=name,ba=float(BA(m,y2)),absoluteLower=bd(m),vsLAST=compare(m,ok[0]),vsCOUNT=compare(m,ok[2]),vsBODY=compare(m,ok[4]),vsVOL=compare(m,ok[19]),vsWICK=compare(m,wok[0]),vsROT=compare(m,sok[rot]),vsLAG7=compare(m,sok[lag]),unseen=int((~np.isin(SC[te,k],np.unique(SC[tr,k]))).sum()),codeDiffRank=int((SC[te,k]!=SC[te,0 if k<3 else 3]).sum()) if k<6 else None,aliasLAST=bool(np.all(spred[k,te]==pred[0,te]))))
            out.append(dict(asset=asset,lo=lo,hi=hi,n=n,results=res,diag=dict(wickDistinct=len(set(tuple(v) for v in wpred[:,te])),wickRankSameBody=int((wpred[0,te]==pred[4,te]).sum()),ownDistinct=len(set(tuple(v) for v in opred[:,te])),own7rot=int((OC[te,1]!=OC[te,2]).sum()),own7lag=int((OC[te,1]!=OC[te,3]).sum()),own21rot=int((OC[te,5]!=OC[te,6]).sum()),own21lag=int((OC[te,5]!=OC[te,7]).sum()),dislocationDistinct=len(set(tuple(v) for v in dpred[:,te])),nearRotDiff=int((DC[te,2]!=DC[te,4]).sum()),nearFarDiff=int((DC[te,2]!=DC[te,3]).sum()),nearLagDiff=int((DC[te,2]!=DC[te,5]).sum()),posLagDiff=int((DC[te,0]!=DC[te,1]).sum()),resDistinct=len(set(tuple(v) for v in zpred[:,te])),disActive=int((ZC[te,4]%13!=0).sum()),uniqueTRAINCAL=len(ids),calBest=NAMES[ids[best]],causalChecks=checks,oppositionDays=int((a[:,41]%4>0).sum()),agreeDays=int((a[:,42]%4>0).sum()),rotationDiff=int((a[:,43]!=a[:,45]).sum()),lagDiff=int((a[:,43]!=a[:,46]).sum()),agreeLagDiff=int((a[:,44]!=a[:,47]).sum()),distinct=len(set(tuple(v) for v in pred[:,te])))))
    return dict(spanfixtures=spanFix,spanprefix=spanPrefix,wickfixtures=wickfix,wickprefix=wickprefix,ownfixtures=ownfix,ownprefix=ownprefix,train=int(tr.sum()),fixtures=fixtures,prefix=prefix,relfixtures=relfixtures,relprefix=relprefix,resfixtures=resfix,resprefix=resprefix,disfixtures=disfix,disprefix=disprefix,rotNonEqual=rotDiff,hashes=HASHES,trim=trim,windows=out)
if __name__=="__main__":print(json.dumps(run(sys.argv[1:]),sort_keys=True,indent=2))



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


SPECS=["COUNT","BODY-POS","VOL-RANK","SPAN-RANK"]
KS=[8,26,26,26]
def codes(d,S,R,i,g):
    v=feat(d,i,g)
    return (v[0],v[2],v[4],v[19],spanfeat(S,R,i,g)[0])
def gate(base,native,f,s,q):
    return int(1-base) if native!=base and sum(int(a!=base and b) for a,b in zip(f,s))>=q else int(base)

# Factorisation conditionnelle des trois tokens, sans cellule jointe.
def factors(x,y):
    # x[:,0] est le signe natif brut; les autres codes contiennent ce signe.
    out=[];support=[]
    for j in (2,3,4):
        a=np.zeros((2,2,13),dtype=int)
        for l in (0,1):
            for b in (0,1):
                k=x[(x[:,0]==l)&(y==b),j]
                assert np.all(k//13==l)
                a[l,b]=np.bincount(k%13,minlength=13)
        p=(a+4/13)/(a.sum(axis=2,keepdims=True)+4)
        out.append(np.log(p[:,1]/p[:,0]))
        support.append(np.min(a,axis=1)>=5)
    return np.array(out),np.array(support)
def combine(x,tab,sup,prior):
    j=np.arange(3)[:,None];l=x[:,0][None,:];z=x[:,2:5].T%13
    v=tab[j,l,z];s=sup[j,l,z]
    return (prior+v.sum(axis=0),prior+v.mean(axis=0),prior+(v*s).mean(axis=0)),s
def factor_fixture():
    n=0
    for v in product((-1.,0.,1.),repeat=3):
        a=np.array(v);b=np.array((True,False,True))
        assert np.isclose(a.sum(),a[::-1].sum())
        assert np.isclose(a.mean(),-(-a).mean())
        assert np.isclose((a*b).mean(),(a[::-1]*b[::-1]).mean())
        n+=1
    x=np.array([[0,0,0,0,0],[1,4,13,13,13]]*6);y=np.array([0,1]*6)
    t,s=factors(x,y);assert np.all(np.isfinite(t)) and not s.any()
    z,_=combine(x,np.zeros_like(t),s,np.array([-.3,.2]*6))
    assert all(np.array_equal(a,np.array([-.3,.2]*6)) for a in z)
    return n+1


def date_pool(x,y,k):
    assert x.shape==y.shape and x.shape[0]==3
    rows=np.zeros((2,k),dtype=int);dates=np.zeros((2,k),dtype=int);weights=np.zeros((2,k),dtype=int);conflict=np.zeros(k,dtype=int)
    for i in range(x.shape[1]):
        xx=x[:,i];yy=y[:,i]
        for c in set(xx):
            mask=xx==c;v=yy[mask];n=len(v);assert n in (1,2,3) and 6%n==0
            c0=int((v==0).sum());c1=n-c0
            rows[:,c]+=[c0,c1];dates[:,c]+=[int(c0>0),int(c1>0)];weights[:,c]+=[6*c0//n,6*c1//n]
            assert 6*c0//n+6*c1//n==6
            conflict[c]+=int(c0>0 and c1>0)
    assert np.all(dates<=rows)
    freq=weights.astype(float)/6+4/k;freq/=freq.sum(axis=1,keepdims=True)
    return (freq[1]>freq[0]).astype(int),np.min(dates,axis=0)>=5,np.min(rows,axis=0)>=5,rows,dates,weights,conflict
def date_fixtures():
    n=0
    for v in product(range(2),repeat=6):
        x=np.array(v[:3])[:,None];y=np.array(v[3:])[:,None];a=date_pool(x,y,2)
        b=date_pool(x[::-1],y[::-1],2)
        assert all(np.array_equal(u,w) for u,w in zip(a,b))
        assert np.all(a[5].sum(axis=0)==6*np.isin(np.arange(2),x))
        n+=1
    return n


def daily_contrib(x,y,k,mode,offset=0):
    # x,y: asset x date; weight one per date-cell; support one per class/date.
    n=x.shape[1];w=np.zeros((n,2,k));s=np.zeros((n,2,k),dtype=int)
    for i in range(n):
        xx=x[:,i];yy=y[:,i]
        if mode=="MATCH":
            a=(i+offset)%len(xx);xx=xx[a:a+1];yy=yy[a:a+1]
        for c in set(xx):
            a=yy[xx==c];z=np.bincount(a,minlength=2)
            w[i,:,c]=z/len(a);s[i,:,c]=z>0
    return w,s
def online_fixture():
    n=0
    for v in product(range(2),repeat=6):
        x=np.array(v[:3])[:,None];y=np.array(v[3:])[:,None]
        w,s=daily_contrib(x,y,2,"POOL")
        a,b=daily_contrib(x[::-1],y[::-1],2,"POOL")
        assert np.array_equal(w,a) and np.array_equal(s,b)
        assert np.array_equal(w.sum(axis=1)[0],np.isin(np.arange(2),x))
        n+=1
    return n
def rolling_predict(tw,ts,w,s,x,base,mode,k):
    n=len(x);p=np.array(base);supported=np.zeros(n,dtype=bool)
    aa=np.concatenate((tw,w),axis=0);bb=np.concatenate((ts,s),axis=0)
    cw=np.concatenate((np.zeros((1,2,k)),np.cumsum(aa,axis=0)),axis=0)
    cs=np.concatenate((np.zeros((1,2,k),dtype=int),np.cumsum(bb,axis=0)),axis=0)
    L=len(tw);assert L==148
    lag=7 if mode=="LAG7" else 1
    for j,c in enumerate(x):
        end=L if mode=="FROZEN" else L+max(0,j-lag+1)
        assert end<=L+j
        a=cw[end]-cw[end-L];b=cs[end]-cs[end-L]
        if min(b[:,c])<5:continue
        f=a+4/k;f/=f.sum(axis=1,keepdims=True)
        p[j]=int(f[1,c]>f[0,c]);supported[j]=True
    return p,supported
def feedback(X,Y,g,k,m,tr,te,base):
    peers=[a for a in range(4) if a!=g];x=X[g,te,k];out={};diag={};pre=0
    for nm,assets in [("NATIVE",[g]),("MATCH",peers),("POOL",peers)]:
        tx=X[assets][:,tr,k];ty=Y[assets][:,tr];xx=X[assets][:,te,k];yy=Y[assets][:,te]
        tw,ts=daily_contrib(tx,ty,m,nm)
        w,s=daily_contrib(xx,yy,m,nm,len(tw))
        # Non-circular label witness: no future labels, first seven dates neutral.
        zw=np.zeros_like(w);zs=np.zeros_like(s)
        zw[7:],zs[7:]=daily_contrib(xx[:,7:],yy[:,:-7],m,nm,len(tw)+7)
        for mode in ("FROZEN","ONLINE","LAG7","SHIFT"):
            a,b=(zw,zs) if mode=="SHIFT" else (w,s)
            p,u=rolling_predict(tw,ts,a,b,x,base,mode,m)
            for stop in range(1,len(x)+1,47):
                pp,ss=rolling_predict(tw,ts,a[:stop],b[:stop],x[:stop],base[:stop],mode,m)
                assert np.array_equal(pp,p[:stop]) and np.array_equal(ss,u[:stop]);pre+=1
            out[nm+"-"+mode]=p
            diag[nm+"-"+mode]=int(u.sum())
    return out,diag,pre


REL_NAMES=[a+b for a in ('RANGE','BODY','SEP') for b in ('','-ROT','-LAG7')]
def ri(d,h,i,body=False):
    c,o,p=d[h,i,0],d[h,i,3],d[h,i-1,0]
    a,b=(min(c,o),max(c,o)) if body else (d[h,i,2],d[h,i,1])
    return a/p-1,b/p-1
def relation(a,b):
    assert a[0]<=a[1] and b[0]<=b[1]
    u=max(a[1],b[1])-min(a[0],b[0]);v=max(Fraction(0),min(a[1],b[1])-max(a[0],b[0]))
    return v/u if u else Fraction(1),-1 if b[1]<a[0] else 1 if b[0]>a[1] else 0
def rel_features(d,i,g):
    ps=[h for h in range(4) if h!=g];l=int(d[g,i,0]>d[g,i-1,0]);s=[int(d[h,i,0]>d[h,i-1,0]) for h in ps]
    def at(j):
        a,b=ri(d,g,j),ri(d,g,j,True);r=[relation(a,ri(d,h,j)) for h in ps];q=[relation(b,ri(d,h,j,True)) for h in ps]
        return rank([v[0] for v in r]),rank([v[0] for v in q]),rank([v[1] for v in r])
    now,old=at(i),at(i-7)
    return tuple(13*l+token(s,w) for a,b in zip(now,old) for w in (a,a[1:]+a[:1],b))
def rel_fixtures():
    iv=[(Fraction(a),Fraction(b)) for a in range(-3,4) for b in range(a,4)];n=0
    for a,b in product(iv,repeat=2):
        j,s=relation(a,b);k,t=relation(b,a)
        assert j==k and s==-t and 0<=j<=1
        assert s==0 or j==0
        assert (j,s)==relation(tuple(2*v+3 for v in a),tuple(2*v+3 for v in b))
        n+=1
    for p,o,c,l,h in [(10,10,12,9,13),(20,21,19,17,22)]:
        for scale in [Fraction(1,3),Fraction(3),Fraction(7,2)]:
            d=np.array([[[Fraction(p),Fraction(p),Fraction(p),Fraction(p),Fraction(0)],[Fraction(c),Fraction(h),Fraction(l),Fraction(o),Fraction(1)]]],dtype=object)
            e=d.copy();e[0,:,:4]*=scale
            for z in [False,True]:assert ri(d,0,1,z)==ri(e,0,1,z);n+=1
    return n


def recurrence_encode(x,y):
    # state is last or seventh previous outcome of the same code, revealed before current origin
    from collections import defaultdict
    h=defaultdict(list);out=[]
    for k,l in zip(x,y):
        a=h[int(k)];out.append((int(k),a[-1] if a else -1,a[-7] if len(a)>=7 else -1));a.append(int(l))
    return np.array(out)
def return_fixture():
    n=0
    for z in product(range(2),repeat=7):
        x=[0]*7+[0];y=list(z)+[0];r=recurrence_encode(x,y)
        assert tuple(r[-1])==(0,z[-1],z[0]) and r[0,1]==r[6,2]==-1
        assert np.array_equal(recurrence_encode(x[:-1],y[:-1]),r[:-1]);n+=1
    return n
def return_compare(X,Y,g,tr,te,k,base):
    # fit native and same-size cyclic foreign sample, preserving one date each.
    peers=[a for a in range(4) if a!=g];assets=[g]+peers
    enc={a:recurrence_encode(np.concatenate((X[a,tr,k],X[a,te,k])),np.concatenate((Y[a,tr],Y[a,te]))) for a in assets}
    n=int(tr.sum());ne=int(te.sum());check=0
    for a in assets:
        for i in [1,n,n+17,n+ne-1]:
            x=np.concatenate((X[a,tr,k],X[a,te,k]));y=np.concatenate((Y[a,tr],Y[a,te]));assert np.array_equal(recurrence_encode(x[:i],y[:i]),enc[a][:i]);check+=1
    target=enc[g][n:];out={};diag={};yt=Y[g,tr];ye=Y[g,te]
    for nm in ['NATIVE','MATCH']:
        if nm=='NATIVE':t=enc[g][:n];labels=yt
        else:
            t=np.array([enc[peers[i%3]][i] for i in range(n)]);labels=np.array([Y[peers[i%3],tr][i] for i in range(n)])
        assert len(t)==len(labels)==148
        nc=np.bincount(labels,minlength=2)
        def table(s):
            m={}
            for z,l in zip(t,labels):
                if s and z[s]<0:continue
                q=(int(z[0]),int(z[s])) if s else (int(z[0]),);v=m.setdefault(q,[0,0]);v[int(l)]+=1
            return m
        def pred(q,m,default):
            v=m.get(q,[0,0]);ok=min(v)>=5
            if not ok:return default,False
            a,b=v[0]*nc[1],v[1]*nc[0]
            return (int(b>a) if a!=b else default),True
        t0=table(0);b=np.array([pred((int(z[0]),),t0,int(base[i]))[0] for i,z in enumerate(target)])
        for s,tag in [(0,'CELL'),(1,'LAST-RETURN'),(2,'SEVENTH-RETURN')]:
            m=table(s);u=[];eligible=0
            for i,z in enumerate(target):
                q=(int(z[0]),int(z[s])) if s else (int(z[0]),)
                p,v=pred(q,m,int(b[i]));u.append(p);eligible+=int(v)
            out[nm+'-'+tag]=np.array(u);diag[nm+'-'+tag]=eligible
    return out,diag,check


def shift_prior_compare(X,Y,g,tr,te,k,base):
    peers=[a for a in range(4) if a!=g];x=X[g,te,k];xt=X[g,tr,k];yt=Y[g,tr];n=len(x);assert len(xt)==148
    out={};diag={};pre=0
    for nm in ['NATIVE','MATCH']:
        if nm=='NATIVE':t=xt;l=yt
        else:
            t=np.array([X[peers[i%3],tr,k][i] for i in range(len(xt))]);l=np.array([Y[peers[i%3],tr][i] for i in range(len(xt))])
        m=KS[k-1];assert np.all((t>=0)&(t<m)) and np.all((x>=0)&(x<m))
        a=np.stack([np.bincount(t[l==j],minlength=m) for j in (0,1)]);p=float(l.mean());s=a.min(axis=0)>=5
        q=np.where(s,(a[1]+4*p)/(a.sum(axis=0)+4),p);hist=np.r_[q[xt],q[x]];z=len(xt)
        routebase=np.where(s[x]&(np.abs(q[x]-p)>1e-12),(q[x]>p).astype(int),base)
        def route(N,L,lag,mode):
            tt=[]
            for i in range(N):
                end=z+(0 if mode=='FROZEN' else max(0,i-lag+1));assert end<=z+i
                tt.append(p if mode=='STATIC' else float(hist[max(0,end-L):end].mean()))
            th=np.array(tt);v=np.where(s[x[:N]]&(np.abs(q[x[:N]]-th)>1e-12),(q[x[:N]]>th).astype(int),routebase[:N]);return v,th
        for tag,L,lag,mode in [('STATIC',90,1,'STATIC'),('TRAIN90',90,1,'FROZEN'),('ONLINE90',90,1,'ONLINE'),('ONLINE148',148,1,'ONLINE'),('LAG7-90',90,7,'ONLINE')]:
            v,th=route(n,L,lag,mode)
            for i in [1,37,99,n-1]:
                a0,b0=route(i,L,lag,mode);assert np.array_equal(a0,v[:i]) and np.array_equal(b0,th[:i]);pre+=1
            name=nm+'-'+tag;out[name]=v;diag[name]=dict(support=int(s[x].sum()),trainPrior=p,meanPrior=float(th.mean()),minPrior=float(th.min()),maxPrior=float(th.max()),changedBase=int((v!=routebase).sum()))
    return out,diag,pre
def prior_fixture():
    n=0
    for a in product(range(2),repeat=7):
        x=np.array(a);cs=np.r_[0,np.cumsum(x)]
        for i in range(1,8):
            assert (cs[i]-cs[max(0,i-3)])/min(i,3)==x[max(0,i-3):i].mean();n+=1
    return n

def run(roots):
    ts,d,trim=read(roots)
    stamp=lambda y,m=1:int(dt.datetime(y,m,1,tzinfo=dt.timezone.utc).timestamp())
    ix=np.arange(32,len(ts)-1);T=ts[ix+1];tr=T<stamp(2018,7)
    Y=(d[:,ix+1,0]>d[:,ix,0]).astype(int)
    R=np.zeros(d.shape[:2],dtype=object);R[:,1:]=d[:,1:,0]/d[:,:-1,0]-1
    S=(d[:,:,1]-d[:,:,2])/d[:,:,3]
    X=np.stack([np.array([codes(d,S,R,i,g) for i in ix]) for g in range(4)])
    fixtures=0;prefix=0
    for b,n,f,s in product(range(2),range(2),product(range(2),repeat=3),product(range(2),repeat=3)):
        u=gate(b,n,f,s,2);v=gate(b,n,f,s,3)
        assert v==b or (u==v==n and all(s))
        assert u==b or n!=b
        assert gate(1-b,1-n,[1-x for x in f],s,2)==1-u
        fixtures+=1
    for g in range(4):
        for j,i in enumerate(ix[::31]):
            assert tuple(X[g,j*31])==codes(d[:,:i+1],S[:,:i+1],R[:,:i+1],i,g);prefix+=1
    sizes=[2]+KS;F={};Fs={};SUP={};SUPs={}
    for g in range(4):
        for k,m in enumerate(sizes):
            x=X[g,tr,k];y=Y[g,tr];ys=np.roll(y,7)
            F[g,k]=(fit(x,y,m)>.5).astype(int);Fs[g,k]=(fit(x,ys,m)>.5).astype(int)
            SUP[g,k]=np.minimum(*[np.bincount(x[y==b],minlength=m) for b in range(2)])>=5
            SUPs[g,k]=np.minimum(*[np.bincount(x[ys==b],minlength=m) for b in range(2)])>=5
    Z=np.stack([np.array([rel_features(d,i,g) for i in ix]) for g in range(4)])
    relPrefix=0
    for g in range(4):
        for j,i in enumerate(ix[::31]):
            assert tuple(Z[g,j*31])==rel_features(d[:,:i+1],i,g);relPrefix+=1
    out=[];onlinePrefix=0;returnPrefix=0;priorPrefix=0
    for g,asset in enumerate(["BTC","ETH","XRP","LTC"]):
        y=Y[g];P={"LAST":F[g,0][X[g,:,0]]};peers=[a for a in range(4) if a!=g];b=P["LAST"]
        for k,name in enumerate(SPECS,1):
            x=X[g,:,k];n=F[g,k][x];f=np.stack([F[a,k][x] for a in peers]);z=np.stack([Fs[a,k][x] for a in peers]);s=np.stack([SUP[a,k][x] for a in peers]);zs=np.stack([SUPs[a,k][x] for a in peers])
            P[name+"-NATIVE"]=n
            jointx=np.concatenate([X[a,tr,k] for a in peers]);jointy=np.concatenate([Y[a,tr] for a in peers]);shift=np.concatenate([np.roll(Y[a,tr],7) for a in peers])
            # Matched number of dates; one peer per date, deterministic cyclic ordering.
            xt=np.stack([X[a,tr,k] for a in peers]);yt=np.stack([Y[a,tr] for a in peers]);ii=np.arange(xt.shape[1]);mx=xt[ii%3,ii];my=yt[ii%3,ii]
            def learn(xx,yy):
                mapv=(fit(xx,yy,sizes[k])>.5).astype(int);supp=np.minimum(*[np.bincount(xx[yy==z],minlength=sizes[k]) for z in range(2)])>=5
                return mapv[x],supp[x]
            v,s=learn(jointx,jointy);m,ms=learn(mx,my);z,zs=learn(jointx,shift)
            P[name+"-POOL"]=v;P[name+"-MATCH"]=m
            P[name+"-POOL-GATE"]=np.where((n!=b)&(v!=b)&s,n,b)
            P[name+"-MATCH-GATE"]=np.where((n!=b)&(m!=b)&ms,n,b)
            P[name+"-SHIFT-GATE"]=np.where((n!=b)&(z!=b)&zs,n,b)

        assert len(P)==25
        basep=fit(X[g,tr,0],Y[g,tr],2)[X[g,:,0]]
        prior=np.log(basep/(1-basep))
        jointx=np.concatenate([X[a,tr] for a in peers]);jointy=np.concatenate([Y[a,tr] for a in peers])
        shift=np.concatenate([np.roll(Y[a,tr],7) for a in peers])
        xt=np.stack([X[a,tr] for a in peers]);yt=np.stack([Y[a,tr] for a in peers]);ii=np.arange(xt.shape[1])
        mx=xt[ii%3,ii];my=yt[ii%3,ii]
        supp={}
        for origin,xx,yy in [('NATIVE',X[g,tr],Y[g,tr]),('POOL',jointx,jointy),('MATCH',mx,my),('SHIFT',jointx,shift)]:
            tab,s=factors(xx,yy);new,active=combine(X[g],tab,s,prior)
            supp[origin]=active
            for mode,v in zip(('SUM','MEAN','SUPPORTED'),new):P['FACT-'+origin+'-'+mode]=np.where(v==0,b,(v>0).astype(int))
        assert len(P)==37
        dateDiag={}
        for k,name in enumerate(SPECS,1):
            x=X[g,:,k];native=P[name+"-NATIVE"]
            xt=np.stack([X[a,tr,k] for a in peers]);yt=np.stack([Y[a,tr] for a in peers]);ys=np.stack([np.roll(Y[a,tr],7) for a in peers])
            w,ds,rs,row,dates,weight,conf=date_pool(xt,yt,sizes[k]);z,zds,zrs,zrow,zdates,zweight,zconf=date_pool(xt,ys,sizes[k])
            assert all(np.array_equal(a,b) for a,b in zip(date_pool(xt[::-1],yt[::-1],sizes[k]),(w,ds,rs,row,dates,weight,conf)))
            assert np.all(~ds|rs)
            P[name+"-DATE-GATE"]=np.where((native!=b)&(P[name+"-POOL"]!=b)&ds[x],native,b)
            P[name+"-WEIGHT-GATE"]=np.where((native!=b)&(w[x]!=b)&ds[x],native,b)
            P[name+"-WEIGHT-SHIFT-GATE"]=np.where((native!=b)&(z[x]!=b)&zds[x],native,b)
            dateDiag[name]=dict(dateSupport=ds,rowSupport=rs,rows=row,dates=dates,weights=weight,conflict=conf,weightedVote=w)
        assert len(P)==49

        for j,(lo,hi) in enumerate([(2019,2020),(2020,2022)]):
            te=(T>=stamp(lo))&(T<stamp(hi));y2=y[te];n=len(y2)
            rng=np.random.default_rng(20261229+g*2+j);bi=((rng.integers(0,n,size=(1000,math.ceil(n/30)))[:,:,None]+np.arange(30))%n).reshape(1000,-1)[:,:n]
            qy=y2[bi];n0=(qy==0).sum(axis=1);n1=(qy==1).sum(axis=1);assert min(n0)>0 and min(n1)>0
            def bd(v):
                w=v[bi];bt=.5*((w*(qy==0)).sum(axis=1)/n0+(w*(qy==1)).sum(axis=1)/n1);return float(np.sort(bt)[50])
            def cmp(v,b):
                diff=v-b;return dict(delta=float(BA(diff,y2)),lower=bd(diff),R=int((diff==1).sum()),D=int((diff==-1).sum()),byClass=[dict(R=int(((diff==1)&(y2==a)).sum()),D=int(((diff==-1)&(y2==a)).sum())) for a in range(2)])
            Q={k:(v[te]==y2).astype(int) for k,v in P.items()};rows=[]
            for name,m in Q.items():
                row=dict(name=name,ba=float(BA(m,y2)),absoluteLower=bd(m),vsLAST=cmp(m,Q["LAST"]),vsCOUNT=cmp(m,Q["COUNT-NATIVE"]))
                if name.startswith("FACT-"):
                    mode=name.split("-")[-1];origin=name.split("-")[1]
                    row.update(vsShift=cmp(m,Q["FACT-SHIFT-"+mode]),vsNative=cmp(m,Q["FACT-NATIVE-"+mode]),vsMatch=cmp(m,Q["FACT-MATCH-"+mode]),supports=[int(u[te].sum()) for u in supp[origin]],allSupported=int(supp[origin][:,te].all(axis=0).sum()),changed=int((P[name][te]!=P["LAST"][te]).sum()))
                elif name!="LAST":
                    spec=next(s for s in SPECS if name.startswith(s+"-"))
                    row.update(vsNative=cmp(m,Q[spec+"-NATIVE"]),vsShift=cmp(m,Q[spec+"-SHIFT-GATE"]),vsMatchGate=cmp(m,Q[spec+"-MATCH-GATE"]),vsPool=cmp(m,Q[spec+"-POOL"]),changed=int((P[name][te]!=P["LAST"][te]).sum()))
                if "-DATE-GATE" in name or "-WEIGHT-" in name:
                    k=SPECS.index(spec)+1;x=X[g,te,k];dd=dateDiag[spec]
                    row.update(vsPoolGate=cmp(m,Q[spec+"-POOL-GATE"]),vsWeightShift=cmp(m,Q[spec+"-WEIGHT-SHIFT-GATE"]),rowSupported=int(dd["rowSupport"][x].sum()),dateSupported=int(dd["dateSupport"][x].sum()),rowOnly=int((dd["rowSupport"][x]&~dd["dateSupport"][x]).sum()),conflicts=int(dd["conflict"].sum()),rowCells=int(dd["rowSupport"].sum()),dateCells=int(dd["dateSupport"].sum()),rawRows=int(dd["rows"].sum()),weightedDateCells=float(dd["weights"].sum()/6))
                rows.append(row)
            # Store only 12 parent arms and paired aggregate comparisons.
            rows=[r for r in rows if "-DATE-GATE" in r["name"] or "-WEIGHT-" in r["name"]]
            assert len(rows)==12
            local=[];pred={};sup={}
            for k,name in enumerate(REL_NAMES):
                x=Z[g,tr,k];yt=Y[g,tr];table=fit(x,yt,26);support=np.minimum(*[np.bincount(x[yt==a],minlength=26) for a in (0,1)])>=5
                test=Z[g,te,k];u=support[test];pred[name]=np.where(u,(table[test]>.5).astype(int),P["LAST"][te]);sup[name]=int(u.sum())
            for k,name in enumerate(REL_NAMES):
                m=(pred[name]==y2).astype(int);baseName=REL_NAMES[(k//3)*3];rot=baseName+'-ROT';lag=baseName+'-LAG7'
                local.append(dict(name=name,ba=float(BA(m,y2)),absoluteLower=bd(m),supports=sup[name],changed=int((pred[name]!=P["LAST"][te]).sum()),vsLAST=cmp(m,Q["LAST"]),vsCOUNT=cmp(m,Q["COUNT-NATIVE"]),vsRot=cmp(m,(pred[rot]==y2).astype(int)),vsLag=cmp(m,(pred[lag]==y2).astype(int)),codeDiffParent=int((Z[g,te,k]!=X[g,te,2]).sum()) ))
            returns=[]
            for k,sp in [(1,'COUNT'),(4,'SPAN')]:
                p,s,ch=return_compare(X,Y,g,tr,te,k,P["LAST"][te]);returnPrefix+=ch
                for name,v in p.items():
                    m=(v==y2).astype(int);b=(p[name.split('-')[0]+'-CELL']==y2).astype(int)
                    returns.append(dict(name=sp+'-'+name,ba=float(BA(m,y2)),supports=s[name],changed=int((v!=P["LAST"][te]).sum()),vsLAST=cmp(m,Q["LAST"]),vsCOUNT=cmp(m,Q["COUNT-NATIVE"]),vsBase=cmp(m,b)))
            priors=[]
            for k,sp in [(1,'COUNT'),(4,'SPAN')]:
                p,s,ch=shift_prior_compare(X,Y,g,tr,te,k,P["LAST"][te]);priorPrefix+=ch
                for name,v in p.items():
                    m=(v==y2).astype(int);b=(p[name.split('-')[0]+'-STATIC']==y2).astype(int)
                    priors.append(dict(name=sp+'-'+name,ba=float(BA(m,y2)),**s[name],actualPrevalence=float(y2.mean()),vsLAST=cmp(m,Q["LAST"]),vsCOUNT=cmp(m,Q["COUNT-NATIVE"]),vsBase=cmp(m,b)))
            out.append(dict(asset=asset,lo=lo,hi=hi,n=n,results=rows,relative=local,returns=returns,priors=priors))
    return dict(priorFixtures=prior_fixture(),priorPrefix=priorPrefix,returnFixtures=return_fixture(),returnPrefix=returnPrefix,relativeFixtures=rel_fixtures(),relativePrefix=relPrefix,dateFixtures=date_fixtures(),factorFixtures=factor_fixture(),train=int(tr.sum()),fixtures=fixtures,prefix=prefix,hashes=HASHES,trim=trim,windows=out)
if __name__=="__main__":print(json.dumps(run(sys.argv[1:]),sort_keys=True,indent=2))

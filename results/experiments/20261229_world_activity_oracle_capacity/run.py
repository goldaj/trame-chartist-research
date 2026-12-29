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
def feat(d,i,g):
    ps=[h for h in range(4) if h!=g];l=int(d[g,i,0]>d[g,i-1,0]);s=[int(d[h,i,0]>d[h,i-1,0]) for h in ps];c=sum(s)
    a=[vals(d,i,h) for h in ps];w,b=[rank([v[k] for v in a]) for k in range(2)]
    central=rank(graph(d,i,ps));tt=times(d,i,ps);wt=rank(tt);wl=rank(times(d,i-7,ps))
    diam=max(tt)-min(tt);disp=0 if diam==0 else 1 if diam<=3 else 2
    m=vote_max(s,tt); lengths=durations(d,i,ps); wd=rank(lengths); wdl=rank(durations(d,i-7,ps)); md=vote_max(s,lengths)
    vv=[vrank(d,h,i) for h in ps];wv=rank(vv);wvl=rank([vrank(d,h,i-7) for h in ps]);vm=vote_max(s,vv)
    active=int(vrank(d,g,i)>=7); lagactive=int(vrank(d,g,i-7)>=7)
    return (l,c,4*l+c,13*l+token(s,w),13*l+token(s,b),13*l+token(s,central),13*l+token(s,wt),13*l+token(s,[8-v for v in wt]),13*l+token(s,wt[1:]+wt[:1]),13*l+token(s,wl),12*l+3*c+disp,2*l+m,8*l+2*c+m,13*l+token(s,wd),13*l+token(s,[8-v for v in wd]),13*l+token(s,wd[1:]+wd[:1]),13*l+token(s,wdl),2*l+md,8*l+2*c+md,13*l+token(s,wv),13*l+token(s,[8-v for v in wv]),13*l+token(s,wv[1:]+wv[:1]),13*l+token(s,wvl),2*l+vm,8*l+2*c+vm,26*active+13*l+token(s,b),8*active+4*l+c,26*lagactive+13*l+token(s,b))

GROUPS={"BASE":[0],"BASIC":[0,1,2,3,4,5],"PARENTS":list(range(19)),"ALL":list(range(28)),"VOLUME":[0,19,23,24,25,26]}
def capacity(ok,y,mask):
    base=ok[0]; correct=(ok.any(axis=0)); gain=correct & ~base
    return dict(n=int(mask.sum()),classes=[int(((y==j)&mask).sum()) for j in range(2)],baseCorrect=[int((base & mask & (y==j)).sum()) for j in range(2)],unresolved=[int((~correct & mask & (y==j)).sum()) for j in range(2)],repairs=[int((gain & mask & (y==j)).sum()) for j in range(2)],wholeGain=float(BA(gain & mask,y)),ceiling=float(BA(base | (gain & mask),y)))
def run(roots):
    ts,d,trim=read(roots);stamp=lambda y,m=1:int(dt.datetime(y,m,1,tzinfo=dt.timezone.utc).timestamp())
    ix=np.arange(32,len(ts)-1);T=ts[ix+1];tr=T<stamp(2018,7);Y=(d[:,ix+1,0]>d[:,ix,0]).astype(int)
    # Exhaustive finite positive control: class imbalance, partition and complement
    checks=0
    for y in product(range(2),repeat=5):
        if len(set(y))<2:continue
        y=np.array(y)
        for base in product(range(2),repeat=5):
            ok=np.array([base,[1,0,1,0,1]],dtype=bool)
            for mask in product(range(2),repeat=5):
                m=np.array(mask,dtype=bool);a=capacity(ok,y,m);b=capacity(ok,y,~m);c=capacity(ok,y,np.ones(5,dtype=bool))
                assert abs(a['wholeGain']+b['wholeGain']-c['wholeGain'])<1e-12
                assert all(a['repairs'][j]+b['repairs'][j]==c['repairs'][j] for j in range(2))
                checks+=1
    out=[]
    for g,asset in enumerate(["BTC","ETH","XRP","LTC"]):
        K=np.array([feat(d,i,g) for i in ix]);y=Y[g]
        pred=np.stack([(fit(K[tr,j],y[tr],k)[K[:,j]]>.5).astype(int) for j,k in enumerate(SIZES)])
        for lo,hi in [(2019,2020),(2020,2022)]:
            te=(T>=stamp(lo))&(T<stamp(hi));y2=y[te];a=K[te];n=len(y2);ok=(pred[:,te]==y2)
            active=a[:,25]>=26;lag=a[:,27]>=26
            entries={}
            for name,jj in GROUPS.items():
                z=ok[jj];allmask=np.ones(n,dtype=bool);q=capacity(z,y2,allmask);v=capacity(z,y2,active);l=capacity(z,y2,~active);lagged=capacity(z,y2,lag)
                shifted=[capacity(z,y2,np.roll(active,k))['wholeGain'] for k in range(1,32)]
                assert abs(v['wholeGain']+l['wholeGain']-q['wholeGain'])<1e-12
                assert all(v['repairs'][j]+l['repairs'][j]==q['repairs'][j] for j in range(2))
                entries[name]={"all":q,"active":v,"inactive":l,"lagged":lagged,"shifted":{"min":min(shifted),"median":float(np.median(shifted)),"max":max(shifted),"geActive":sum(s>=v['wholeGain'] for s in shifted),"n":len(shifted)}}
            out.append(dict(asset=asset,lo=lo,hi=hi,n=n,ba=[dict(name=name,ba=float(BA(ok[j],y2))) for j,name in enumerate(NAMES)],groups=entries))
    return dict(train=int(tr.sum()),fixtures=checks,hashes=HASHES,trim=trim,windows=out)
if __name__=="__main__":print(json.dumps(run(sys.argv[1:]),sort_keys=True,indent=2))

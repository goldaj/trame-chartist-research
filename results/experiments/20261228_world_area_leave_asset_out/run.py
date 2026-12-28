"""World D1 robust dominance rank context. Six input directories as in the world-leadership pilot."""
import os
for k in ("OPENBLAS_NUM_THREADS","OMP_NUM_THREADS","MKL_NUM_THREADS"):os.environ[k]="1"
import numpy as np
import datetime as dt, json, calendar, hashlib, sys, math
from pathlib import Path
from fractions import Fraction
import itertools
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






def sign(x):return int(x>0)-int(x<0)
def rank(a):return [sum(y<x for y in a) for x in a]
def area(x,y):return sum(x[i]*y[(i+1)%5]-x[(i+1)%5]*y[i] for i in range(5))
def triangles(x,y):return sum((x[i]-x[0])*(y[i+1]-y[0])-(x[i+1]-x[0])*(y[i]-y[0]) for i in range(1,4))
def assoc(x,y):return sign(sum(sign(x[j]-x[i])*sign(y[j]-y[i]) for i in range(5) for j in range(i+1,5)))
def emit(a,b):
    x=rank(a);y=rank(b);return assoc(x,y)+1,area(x,y)
def vote(z):
    counts=[z.count(i) for i in range(3)]
    return counts.index(max(counts)) if max(counts)>=2 else 3
NAMES=["LAST","COUNT","COUNT-AREA","COUNT-ASSOC","COUNT-PEER"];SIZES=[2,8,24,24,32]
PRIOR=[{"asset":"BTC","lo":2019,"ba":[0.5100522899386946,0.5196838562327203,0.5254838321913692,0.523214929679048,0.5293304483711985]},{"asset":"BTC","lo":2020,"ba":[0.573618844975629,0.5901051805574419,0.5554838758356346,0.5657114400832994,0.582012917440053]},{"asset":"ETH","lo":2019,"ba":[0.5651004088504088,0.5339556277056277,0.5371873496873497,0.5351280663780664,0.5207130832130832]},{"asset":"ETH","lo":2020,"ba":[0.5527075866866277,0.5550628317379667,0.5573953938514117,0.5578188086921018,0.5557471003644392]},{"asset":"XRP","lo":2019,"ba":[0.5809954751131221,0.5626696832579186,0.5644042232277526,0.5723227752639517,0.5472850678733032]},{"asset":"XRP","lo":2020,"ba":[0.566839378238342,0.575381091837501,0.5556431628745213,0.5480250807238868,0.5754712022227229]},{"asset":"LTC","lo":2019,"ba":[0.5370870870870871,0.5308558558558558,0.5264264264264265,0.525,0.5206456456456456]},{"asset":"LTC","lo":2020,"ba":[0.5324547570774198,0.5153337838852594,0.5425358564241195,0.5183862731846512,0.528621311106105]}]
def run(roots):
    fx=nonzero=0;joint=set()
    for q in product(range(3),repeat=10):
        a,b=q[:5],q[5:];s,h=emit(a,b);x,y=rank(a),rank(b)
        assert h==triangles(x,y) and h==emit(a[1:]+a[:1],b[1:]+b[:1])[1]
        assert emit(a[::-1],b[::-1])==(s,-h) and emit(b,a)[1]==-h
        assert emit(tuple(v*v+2 for v in a),tuple(3*v+7 for v in b))==(s,h)
        joint.add(3*s+sign(h)+1);nonzero+=h!=0;fx+=1
    assert fx==59049 and joint==set(range(9)) and nonzero==47510
    count=0
    for z in product(range(3),repeat=3):
        v=vote(list(z));assert v==vote(list(z)[::-1]);assert (v!=3)==(len(set(z))<3);count+=1
    ts,d,trim=read(roots);c=d[:,:,0];vol=d[:,:,4];S=np.zeros((4,len(ts)),dtype=int);S[:,1:]=(c[:,1:]>c[:,:-1]).astype(int)
    C=np.full((4,len(ts)), -1,dtype=int);F=C.copy()
    for i in range(4):
        for t in range(4,len(ts)):
            s,h=emit(c[i,t-4:t+1],vol[i,t-4:t+1]);C[i,t]=sign(h)+1;F[i,t]=s
    ix=np.arange(5,len(ts)-1);tt=ts[ix+1];stamp=lambda y:int(dt.datetime(y,1,1,tzinfo=dt.timezone.utc).timestamp())
    coins=['BTC','ETH','XRP','LTC'];out=[]

    XX=[];YY=[]
    for g in range(4):
        peers=[i for i in range(4) if i!=g];l=S[g,ix];y=S[g,ix+1];K=4*l+S[peers][:,ix].sum(axis=0)
        own=C[g,ix];asc=F[g,ix];peer=np.array([vote(C[peers,t].tolist()) for t in ix])
        X=np.array([l,K,3*K+own,3*K+asc,4*K+peer]);assert all(np.max(x)<s and np.min(x)>=0 for x,s in zip(X,SIZES));XX.append(X);YY.append(y)
    parity=0
    for g in range(4):
        for lo,hi in [(2019,2020),(2020,2022)]:
            tr=tt<stamp(lo);te=(tt>=stamp(lo))&(tt<stamp(hi));yte=YY[g][te];n=len(yte)
            rng=np.random.default_rng(20261228+g*2+lo-2019);ii=((rng.integers(0,n,size=(1000,math.ceil(n/30)))[:,:,None]+np.arange(30))%n).reshape(1000,-1)[:,:n]
            def ba(v):return float((v[yte==0].mean()+v[yte==1].mean())/2)
            def cmp(a,b):
                diff=(a==yte).astype(int)-(b==yte).astype(int);yy=yte[ii];dv=diff[ii];n0=(yy==0).sum(axis=1);n1=(yy==1).sum(axis=1);ok=(n0>0)&(n1>0);m=.5*((dv*(yy==0)).sum(axis=1)[ok]/n0[ok]+(dv*(yy==1)).sum(axis=1)[ok]/n1[ok])
                return dict(delta=ba(diff),lower=float(np.sort(m)[int(.05*len(m))]),repairs=int((diff==1).sum()),harms=int((diff==-1).sum()),flips=int((a!=b).sum()))
            modes=[("NATIVE",[g]),("SINGLE",[(g+1)%4]),("POOL-OTHER",[j for j in range(4) if j!=g])]
            dd={};nn={}
            for mode,donors in modes:
                xt=np.concatenate([XX[j][:,tr] for j in donors],axis=1);yt=np.concatenate([YY[j][tr] for j in donors]);assert len(yt)==int(tr.sum())*len(donors);nn[mode]=len(yt)
                dd[mode]=np.array([fit(xt[i],yt,s)[XX[g][i,te]] for i,s in enumerate(SIZES)])>.5
            ref=next(x for x in PRIOR if x["asset"]==coins[g] and x["lo"]==lo)
            for i,a in enumerate(dd["NATIVE"]):assert abs(ba(a==yte)-ref["ba"][i])<1e-12;parity+=1
            results=[]
            for mode,donors in modes:
                d=dd[mode];results.append(dict(mode=mode,donors=[coins[j] for j in donors],train=nn[mode],arms=[dict(name=name,ba=ba(d[i]==yte),vsCOUNT=cmp(d[i],d[1]),vsNATIVE=cmp(d[i],dd["NATIVE"][i]),vsLAST_NATIVE=cmp(d[i],dd["NATIVE"][0])) for i,name in enumerate(NAMES)]))
            out.append(dict(asset=coins[g],lo=lo,hi=hi,n=n,classes=np.bincount(yte,minlength=2).tolist(),results=results))
    return dict(fixtures=fx,joint=sorted(joint),nonzero=nonzero,vote_fixtures=count,parity=parity,hashes=HASHES,trim=trim,windows=out)
if __name__=='__main__':print(json.dumps(run(sys.argv[1:]),sort_keys=True,indent=2))

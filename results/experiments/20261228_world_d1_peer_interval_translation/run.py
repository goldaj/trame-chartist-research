"""World D1 robust dominance rank context. Six input directories as in the world-leadership pilot."""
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
                days.append(t);v.append([Fraction(row['close']),Fraction(row['high']),Fraction(row['low']),Fraction(row['open'])])
        if i==0:ts=days
        else:assert ts==days
        vals.append(v)
    return np.array(ts),np.array(vals,dtype=object),trim


def fit(x,y,k):
    f=np.stack([np.bincount(x[y==a],minlength=k)+4/k for a in range(2)]);f/=f.sum(axis=1,keepdims=True)
    return f[1]/(f[0]+f[1])





def sign(x):return int(x>0)-int(x<0)

def fields(h0,l0,h,l):
    a=sign(h-h0);b=sign(l-l0)
    return [a if a==b else 0,sign((h+l)-(h0+l0)),a,b,sign((h-l)-(h0-l0)),a+b]
def run(roots):
    alpha=[(h,l) for l in range(5) for h in range(l,5)]
    fixtures=distinct=tie=0
    for (h0,l0),(h,l) in product(alpha,repeat=2):
        a=fields(h0,l0,h,l);d,m,hi,lo,w,z=a
        assert d==(sign(hi+lo) if hi and lo else 0)
        assert a==fields(h0+7,l0+7,h+7,l+7)
        b=fields(-l0,-h0,-l,-h)
        assert b==[-d,-m,-lo,-hi,w,-z]
        distinct+=d!=m;tie+=int(hi==0 or lo==0);fixtures+=1
    assert distinct>0
    ts,d,trim=read(roots);c=d[:,:,0];S=np.zeros((4,len(ts)),dtype=int);S[:,1:]=(c[:,1:]>c[:,:-1]).astype(int)
    F=np.zeros((6,4,len(ts)),dtype=int)
    for i in range(4):
        for t in range(1,len(ts)):
            F[:,i,t]=fields(d[i,t-1,1],d[i,t-1,2],d[i,t,1],d[i,t,2])
    ix=np.arange(34,len(ts)-1);tt=ts[ix+1];stamp=lambda y:int(dt.datetime(y,1,1,tzinfo=dt.timezone.utc).timestamp())
    out=[];coins=['BTC','ETH','XRP','LTC'];names=['LAST','COUNT','OWN-D','PEER-D','JOINT-D','PEER-MID','PEER-HIGH','PEER-LOW','PEER-WIDTH','PEER-BOTH','PEER-LAG-D','OWN-MID']
    sizes=[2,8,24,56,168,56,56,56,56,104,56,24]
    for g in range(4):
        peers=[i for i in range(4) if i!=g];l=S[g,ix];y=S[g,ix+1];K=4*l+S[peers][:,ix].sum(axis=0)
        D,M,H,L,W,B=[F[j,peers][:,ix].sum(axis=0) for j in range(6)]
        a=F[0,g,ix]+1;m=F[1,g,ix]+1;lag=F[0,peers][:,ix-1].sum(axis=0)
        X=[l,K,3*K+a,7*K+D+3,21*K+3*(D+3)+a,7*K+M+3,7*K+H+3,7*K+L+3,7*K+W+3,13*K+B+6,7*K+lag+3,3*K+m]
        assert all(np.max(x)<s and np.min(x)>=0 for x,s in zip(X,sizes))
        for lo,hi in [(2019,2020),(2020,2022)]:
            tr=tt<stamp(lo);te=(tt>=stamp(lo))&(tt<stamp(hi));yte=y[te];n=len(yte)
            prob=[fit(x[tr],y[tr],s)[x[te]] for x,s in zip(X,sizes)];dec=np.array(prob)>.5
            rng=np.random.default_rng(20261228+g*2+lo-2019);ii=((rng.integers(0,n,size=(1000,math.ceil(n/30)))[:,:,None]+np.arange(30))%n).reshape(1000,-1)[:,:n]
            def ba(v):return float((v[yte==0].mean()+v[yte==1].mean())/2)
            def cmp(a,b):
                diff=(a==yte).astype(int)-(b==yte).astype(int);yy=yte[ii];dd=diff[ii];n0=(yy==0).sum(axis=1);n1=(yy==1).sum(axis=1);ok=(n0>0)&(n1>0);m=.5*((dd*(yy==0)).sum(axis=1)[ok]/n0[ok]+(dd*(yy==1)).sum(axis=1)[ok]/n1[ok])
                return dict(delta=ba(diff),lower=float(np.sort(m)[int(.05*len(m))]),repairs=int((diff==1).sum()),harms=int((diff==-1).sum()),flips=int((a!=b).sum()))

            results=[dict(name=name,ba=ba(dec[j]==yte),vsCOUNT=cmp(dec[j],dec[1]),vsLAST=cmp(dec[j],dec[0]),vsMID=cmp(dec[j],dec[5]),vsBOTH=cmp(dec[j],dec[9]),vsLAG=cmp(dec[j],dec[10]),vsHIGH=cmp(dec[j],dec[6]),vsLOW=cmp(dec[j],dec[7])) for j,name in enumerate(names)]
            out.append(dict(asset=coins[g],lo=lo,hi=hi,n=n,train=int(tr.sum()),D_diff_MID=int((D[te]!=M[te]).sum()),D_diff_HIGH=int((D[te]!=H[te]).sum()),D_diff_LOW=int((D[te]!=L[te]).sum()),D_diff_BOTH=int((2*D[te]!=B[te]).sum()),D_diff_LAG=int((D[te]!=lag[te]).sum()),ties=int((F[2,peers][:,ix][:,te]==0).sum()+(F[3,peers][:,ix][:,te]==0).sum()),results=results))
    return dict(fixtures=fixtures,distinct=distinct,tie=tie,hashes=HASHES,trim=trim,windows=out)
if __name__=='__main__':print(json.dumps(run(sys.argv[1:]),sort_keys=True,indent=2))

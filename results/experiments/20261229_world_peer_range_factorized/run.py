"""Factorized causal peer count and range orientation likelihood."""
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





def rel(a,b):
    if b[1]<a[0]:return -1
    if b[0]>a[1]:return 1
    if (b[0]>=a[0] and b[1]<=a[1]) or (b[0]<=a[0] and b[1]>=a[1]):return 0
    return 1 if b[0]>a[0] else -1
def sign(x):return int(x>0)-int(x<0)
def factored(base,feature,s,y,tr,te,k):
    # Base odds are already balanced. Conditional feature likelihood does not reuse last-sign evidence.
    a=np.stack([np.bincount(feature[tr&(s==z)&(y==q)],minlength=k)+4/k for q in range(2) for z in range(2)]).reshape(2,2,k)
    a/=a.sum(axis=2,keepdims=True)
    rr=a[1,s[te],feature[te]]/a[0,s[te],feature[te]]
    odds=base/(1-base)*rr
    return odds/(1+odds)
def run(roots):
    fixtures=diff=0
    iv=[(a,b) for a in range(6) for b in range(a,6)]
    for a in iv:
        for b in iv:
            k=rel(a,b)
            assert rel(b,a)==-k and rel((-a[1],-a[0]),(-b[1],-b[0]))==-k
            assert rel(tuple(2*v+3 for v in a),tuple(2*v+3 for v in b))==k
            diff+=k!=sign(sum(b)-sum(a));fixtures+=1
    assert fixtures==441 and diff>0
    # Constant feature given s and equal conditional class counts: LR=1.
    s=np.array([0,0,1,1]);y=np.array([0,1,0,1]);f=np.array([1,1,2,2]);tr=np.ones(4,dtype=bool);te=tr.copy();b=np.array([.2,.3,.7,.8]);assert np.allclose(factored(b,f,s,y,tr,te,7),b,rtol=0,atol=1e-15)
    ts,d,trim=read(roots);c=d[:,:,0];S=np.zeros((4,len(ts)),dtype=int);S[:,1:]=(c[:,1:]>c[:,:-1]).astype(int)
    R=np.zeros_like(S);M=np.zeros_like(S);W=np.zeros_like(S)
    for g in range(4):
        for t in range(1,len(ts)):
            a=(d[g,t-1,2],d[g,t-1,1]);b=(d[g,t,2],d[g,t,1]);R[g,t]=rel(a,b);M[g,t]=sign(sum(b)-sum(a));W[g,t]=sign(b[1]-b[0]-a[1]+a[0])
    ix=np.arange(70,len(ts)-1);tt=ts[ix+1];stamp=lambda y:int(dt.datetime(y,1,1,tzinfo=dt.timezone.utc).timestamp())
    out=[];coins=['BTC','ETH','XRP','LTC'];names=['LAST','COUNT','RANGE','MID','JOINT','FACT-RANGE','FACT-MID','FACT-LAG']
    sizes=[2,8,8,14,14,14,14,56]
    for g in range(4):
        peers=[i for i in range(4) if i!=g];l=S[g,ix];y=S[g,ix+1];bits=S[peers][:,ix];b=bits.sum(axis=0);prev=S[peers][:,ix-1];q=prev.sum(axis=0)
        v=R[peers][:,ix].sum(axis=0)+3;m=M[peers][:,ix].sum(axis=0)+3;w=W[peers][:,ix].sum(axis=0)+3;lag=R[peers][:,ix-1].sum(axis=0)+3
        keys=[l,4*l+b,4*l+q,7*l+v,7*l+m,7*l+w,7*l+lag,28*l+7*b+v]
        assert all(np.all((x>=0)&(x<k)) for x,k in zip(keys,sizes))
        for lo,hi in [(2019,2020),(2020,2022)]:
            tr=tt<stamp(lo);te=(tt>=stamp(lo))&(tt<stamp(hi));yte=y[te];n=len(yte)
            raw=[fit(x[tr],y[tr],k)[x[te]] for x,k in zip(keys,sizes)]
            p=[raw[0],raw[1],raw[3],raw[4],raw[7],factored(raw[1],v,l,y,tr,te,7),factored(raw[1],m,l,y,tr,te,7),factored(raw[1],lag,l,y,tr,te,7)]
            dec=np.array(p)>.5
            rng=np.random.default_rng(20261228+g*2+lo-2019);ii=((rng.integers(0,n,size=(1000,math.ceil(n/30)))[:,:,None]+np.arange(30))%n).reshape(1000,-1)[:,:n]
            def ba(v):return float((v[yte==0].mean()+v[yte==1].mean())/2)
            def cmp(a,b):
                diff=(a==yte).astype(int)-(b==yte).astype(int);yy=yte[ii];dd=diff[ii];n0=(yy==0).sum(axis=1);n1=(yy==1).sum(axis=1);ok=(n0>0)&(n1>0);m=.5*((dd*(yy==0)).sum(axis=1)[ok]/n0[ok]+(dd*(yy==1)).sum(axis=1)[ok]/n1[ok])
                return dict(delta=ba(diff),lower=float(np.sort(m)[int(.05*len(m))]),repairs=int((diff==1).sum()),harms=int((diff==-1).sum()),flips=int((a!=b).sum()))
            results=[dict(name=name,ba=ba(dec[j]==yte),NLL_bal=ba(-np.log(np.where(yte==1,p[j],1-p[j]))),vsCOUNT=cmp(dec[j],dec[1]),vsLAST=cmp(dec[j],dec[0]),vsRANGE=cmp(dec[j],dec[2]),vsJOINT=cmp(dec[j],dec[4]),vsFACT_LAG=cmp(dec[j],dec[7])) for j,name in enumerate(names)]
            out.append(dict(asset=coins[g],lo=lo,hi=hi,n=n,train=int(tr.sum()),rangeMidDiff=int((v[te]!=m[te]).sum()),lagDiff=int((v[te]!=lag[te]).sum()),rangeCloseDiff=int((v[te]!=(2*b[te])).sum()),support=[int(len(np.unique(k[tr]))) for k in keys],results=results))
    return dict(fixtures=fixtures,fixtureDifferent=diff,hashes=HASHES,trim=trim,windows=out)
if __name__=='__main__':print(json.dumps(run(sys.argv[1:]),sort_keys=True,indent=2))

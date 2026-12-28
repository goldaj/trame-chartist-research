"""Causal peer self-forecast vote, not target reliability."""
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





def update_delta(s):
    f=np.zeros((2,2),dtype=int);d=[Fraction(0)]*len(s)
    def p(k):
        a,b=[Fraction(int(f[y,k])*2+4,int(f[y].sum())*2+8) for y in range(2)]
        return b/(a+b)
    for t in range(2,len(s)):
        x=int(s[t-1]);y=int(s[t]);before=p(y);f[y,x]+=1;d[t]=p(y)-before
        assert d[t]!=0 and (d[t]>0)==bool(x)
    return d
def vote(x):
    z=sum(x);m=max(map(abs,x));a=sum(v for v in x if abs(v)==m)
    return int(z>0)+int(z>=0),int(a>0)+int(a>=0)
def run(roots):
    fixtures=prefixes=0
    for x in product((0,1),repeat=9):
        a=update_delta(x)
        for t in range(2,len(x)):
            assert update_delta(x[:t+1])[-1]==a[t];prefixes+=1
        fixtures+=1
    assert (fixtures,prefixes)==(512,3584)
    for x in product([-2,-1,1,2],repeat=3):
        a=vote(x)
        assert all(vote(y)==a for y in (x[::-1],x[1:]+x[:1],tuple(2*v for v in x)))
        assert vote(tuple(-v for v in x))==tuple(2-v for v in a)
    ts,d,trim=read(roots);c=d[:,:,0];S=np.zeros((4,len(ts)),dtype=int);S[:,1:]=(c[:,1:]>c[:,:-1]).astype(int)
    ix=np.arange(38,len(ts)-1);tt=ts[ix+1];stamp=lambda y:int(dt.datetime(y,1,1,tzinfo=dt.timezone.utc).timestamp())
    I=np.array([update_delta(s) for s in S],dtype=object)
    out=[];coins=['BTC','ETH','XRP','LTC'];names=['LAST','COUNT','PREV','INNOV','MAX','JOINT','DELAY','FLIP']
    sizes=[2,8,8,6,6,24,6,8]
    for g in range(4):
        peers=[i for i in range(4) if i!=g];l=S[g,ix];y=S[g,ix+1];bits=S[peers][:,ix];b=bits.sum(axis=0);prev=S[peers][:,ix-1];q=prev.sum(axis=0)
        qq=np.array([vote(I[peers,t]) for t in ix]);a=qq[:,0];m=qq[:,1];lag=np.array([vote(I[peers,t-1])[0] for t in ix]);flip=(bits!=prev).sum(axis=0)
        assert np.array_equal((I[peers][:,ix]>0).sum(axis=0),q)
        keys=[l,4*l+b,4*l+q,3*l+a,3*l+m,12*l+3*b+a,3*l+lag,4*l+flip]
        assert all(np.all((x>=0)&(x<k)) for x,k in zip(keys,sizes))
        for lo,hi in [(2019,2020),(2020,2022)]:
            tr=tt<stamp(lo);te=(tt>=stamp(lo))&(tt<stamp(hi));yte=y[te];n=len(yte)
            p=[fit(x[tr],y[tr],k)[x[te]] for x,k in zip(keys,sizes)]
            dec=np.array(p)>.5
            rng=np.random.default_rng(20261228+g*2+lo-2019);ii=((rng.integers(0,n,size=(1000,math.ceil(n/30)))[:,:,None]+np.arange(30))%n).reshape(1000,-1)[:,:n]
            def ba(v):return float((v[yte==0].mean()+v[yte==1].mean())/2)
            def cmp(a,b):
                diff=(a==yte).astype(int)-(b==yte).astype(int);yy=yte[ii];dd=diff[ii];n0=(yy==0).sum(axis=1);n1=(yy==1).sum(axis=1);ok=(n0>0)&(n1>0);m=.5*((dd*(yy==0)).sum(axis=1)[ok]/n0[ok]+(dd*(yy==1)).sum(axis=1)[ok]/n1[ok])
                return dict(delta=ba(diff),lower=float(np.sort(m)[int(.05*len(m))]),repairs=int((diff==1).sum()),harms=int((diff==-1).sum()),flips=int((a!=b).sum()))
            results=[dict(name=name,ba=ba(dec[j]==yte),NLL_bal=ba(-np.log(np.where(yte==1,p[j],1-p[j]))),vsCOUNT=cmp(dec[j],dec[1]),vsLAST=cmp(dec[j],dec[0]),vsPREV=cmp(dec[j],dec[2]),vsLAG=cmp(dec[j],dec[6]),vsMAX=cmp(dec[j],dec[4])) for j,name in enumerate(names)]
            out.append(dict(asset=coins[g],lo=lo,hi=hi,n=n,train=int(tr.sum()),positiveVotes=q[te].tolist().count(3),weightedMajorityDiff=int((a[te]!=2*(q[te]>=2)).sum()),maxDiff=int((m[te]!=a[te]).sum()),lagDiff=int((a[te]!=lag[te]).sum()),neutral=int((a[te]==1).sum()),support=[int(len(np.unique(k[tr]))) for k in keys],results=results))
    return dict(fixtures=fixtures,prefixes=prefixes,voteFixtures=64,hashes=HASHES,trim=trim,windows=out)
if __name__=='__main__':print(json.dumps(run(sys.argv[1:]),sort_keys=True,indent=2))

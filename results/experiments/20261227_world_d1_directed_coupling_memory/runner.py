"""Shared asset-relative grammar. Six input directories as in the world-leadership pilot."""
import os
for k in ("OPENBLAS_NUM_THREADS","OMP_NUM_THREADS","MKL_NUM_THREADS"):os.environ[k]="1"
import numpy as np
import datetime as dt, json, calendar, hashlib, sys, math
from pathlib import Path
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
                days.append(t);v.append([c,h,l,vol])
        if i==0:ts=days
        else:assert ts==days
        vals.append(v)
    return np.array(ts),np.array(vals),trim


NAMES=["LAST","EQUAL","STATIC","ROLL","STALE","UNWEIGHTED","FLIP-WEIGHTS"]
def corr(a,b):
    a=np.asarray(a,dtype=float);b=np.asarray(b,dtype=float)
    a=a-a.mean();b=b-b.mean()
    den=float(np.sqrt((a@a)*(b@b)))
    return float((a@b)/den) if den>0 else 0.
def weights(s,t,g,others,delay=0):
    u=np.arange(t-28-delay,t-delay)
    return np.array([corr(s[i,u-2],s[g,u]) for i in others])
def votes(s,t,g,others,static):
    z=s[others,t-1];w=weights(s,t,g,others)
    old=weights(s,t,g,others,7)
    return [int(np.sign(v)) for v in (sum(z),static@z,w@z,old@z,np.sign(w)@z,np.roll(w,1)@z)]
def classify(x,y,e):
    prior=float(y.mean());n=np.bincount(x[:,0],minlength=2);k=np.bincount(x[:,0],weights=y,minlength=2)
    last=(k+.5)/(n+1)
    out=[last[e[:,0]]>prior]
    for j in range(1,len(NAMES)):
        p=3*x[:,0]+x[:,j]+1;q=3*e[:,0]+e[:,j]+1
        n=np.bincount(p,minlength=6);k=np.bincount(p,weights=y,minlength=6)
        probs=np.where(n>=20,(k+.5)/(n+1),np.repeat(last,3))
        out.append(probs[q]>prior)
    return np.array(out)
def ba(y,p):
    return float((np.mean(p[y==0]==0)+np.mean(p[y==1]==1))/2)
def run(roots):
    ts,d,trim=read(roots)
    s=np.ones((4,len(ts)),dtype=int);s[:,1:]=np.where(d[:,1:,0]>d[:,:-1,0],1,-1)
    fx=np.array([[(-1)**(t+i) for t in range(100)] for i in range(4)])
    assert corr(np.ones(5),np.arange(5))==0. and abs(corr([1,-1,1,-1],[-1,1,-1,1])+1)<1e-12
    a=votes(fx,50,0,[1,2,3],np.array([.2,.3,.4]));q=fx.copy();q[:,51:]*=-1
    assert a==votes(q,50,0,[1,2,3],np.array([.2,.3,.4]))
    cut=int(dt.datetime(2020,1,1,tzinfo=dt.timezone.utc).timestamp())
    idx=np.array([t for t in range(38,len(ts)-1) if np.min(d[:,t-38:t+1,3])>0])
    tr=idx[ts[idx+1]<cut];te=idx[ts[idx+1]>=cut];assert tr[-1]<te[0] and len(te)>700
    seed=20261227
    def rng():
        nonlocal seed
        seed^=(seed<<13)&0xffffffff;seed^=seed>>17;seed^=(seed<<5)&0xffffffff;seed&=0xffffffff
        return seed/4294967296
    samples=[]
    for _ in range(1000):
        v=[]
        while len(v)<len(te):
            st=int(rng()*len(te));v.extend((st+np.arange(30))%len(te))
        samples.append(v[:len(te)])
    ix=np.array(samples,dtype=int);out=[]
    for g,asset in enumerate(["BTC","ETH","XRP","LTC"]):
        others=[i for i in range(4) if i!=g]
        static=np.array([corr(s[i,tr-1],s[g,tr+1]) for i in others])
        x=np.array([[int(s[g,t]>0),*votes(s,t,g,others,static)] for t in tr])
        e=np.array([[int(s[g,t]>0),*votes(s,t,g,others,static)] for t in te])
        y=(s[g,tr+1]>0).astype(int);z=(s[g,te+1]>0).astype(int)
        pred=classify(x,y,e);base=pred[0];b=ba(z,base);rolled=pred[3]
        zz=z[ix];n0=(zz==0).sum(axis=1);n1=(zz==1).sum(axis=1);assert min(n0)>0 and min(n1)>0
        def bound(diff):
            ds=diff[ix];v=(np.sum(ds*(zz==0),axis=1)/n0+np.sum(ds*(zz==1),axis=1)/n1)/2
            return float(np.sort(v)[50])
        for name,p in zip(NAMES,pred):
            delta=(p==z).astype(int)-(base==z).astype(int)
            against=(rolled==z).astype(int)-(p==z).astype(int)
            out.append({"asset":asset,"name":name,"ba":ba(z,p),"delta":ba(z,p)-b,"lower":bound(delta),"flips":int(np.sum(p!=base)),"repairs":int(np.sum(delta==1)),"harms":int(np.sum(delta==-1)),"roll_comparison_lower":bound(against),"roll_different":int(np.sum(p!=rolled))})
    return {"fixtures":"PASS","train":len(tr),"monitor":len(te),"trim":trim,"results":out}
if __name__=="__main__":
    print(json.dumps(run(sys.argv[1:]),sort_keys=True,indent=2))

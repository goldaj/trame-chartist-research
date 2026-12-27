"""Shared asset-relative grammar. Six input directories as in the world-leadership pilot."""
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
                days.append(t);v.append([Fraction(row['close']),h,l,vol])
        if i==0:ts=days
        else:assert ts==days
        vals.append(v)
    return np.array(ts),np.array(vals,dtype=object),trim



ST=sorted({w for k in range(1,5) for w in product(range(k),repeat=4) if set(w)==set(range(k))});SM=((np.arange(16)[:,None]>>np.arange(3,-1,-1))&1)
def enc(x):return int(np.asarray(x)@np.array([8,4,2,1]))
def rank(a):return tuple(sorted(set(a)).index(x) for x in a)
def legal(s,r):
    return all((r[i]!=r[j] or s[i]==s[j]) and (r[i]>=r[j] or s[i]<=s[j]) for i in range(4) for j in range(4))
M=np.array([[legal(s,r) for r in ST] for s in SM]);assert M.sum()==308
for r in ST:
    j=ST.index(r);assert M[:,j].sum()==len(set(r))+1
def norm(a):return a/a.sum()
def distributions(cnt):
    s=norm(cnt.sum(axis=1)+.5);r=norm(cnt.sum(axis=0)+.5);p=s[:,None]*r[None,:]
    lock=s[:,None]*(r[None,:]*M)/(r[None,:]*M).sum(axis=1,keepdims=True)
    assert np.allclose(lock.sum(axis=1),s,atol=1e-14)
    out=[p,norm(p*M),norm(cnt+.5*M),lock];assert all(np.isclose(x.sum(),1,atol=1e-12) for x in out)
    assert all(np.all(x[~M]==0) for x in out[1:]);return out
def run(roots):
    ts,d,trim=read(roots);c=d[:,:,0];v=d[:,:,3];rs=[None]+[[c[g,t]/c[g,t-1] for g in range(4)] for t in range(1,len(ts))]
    data=[]
    for t in range(2,len(ts)-1):
        if np.min(v[:,t-2:t+1])<=0:continue
        a,z=rs[t],rs[t+1];s=enc([int(x>1) for x in z]);k=ST.index(rank(z));assert M[s,k];data.append((ts[t+1],enc([int(x>1) for x in a]),s,k))
    cut=int(dt.datetime(2020,1,1,tzinfo=dt.timezone.utc).timestamp());tr=np.array([x for x in data if x[0]<cut]);te=np.array([x for x in data if x[0]>=cut]);root=np.zeros((16,75));np.add.at(root,(tr[:,2],tr[:,3]),1);cond=np.zeros((16,16,75));np.add.at(cond,(tr[:,1],tr[:,2],tr[:,3]),1)
    rt=distributions(root);table=np.array([rt+distributions(c) for c in cond]);pred=table[te[:,1]].transpose(1,0,2,3).reshape(8,len(te),1200);y=te[:,2]*75+te[:,3];idx=np.arange(len(y));nll=-np.log(pred[:,idx,y]);top=pred.argmax(axis=2);lb=SM[te[:,2],0];prior=SM[tr[:,2],0].mean();prob=pred.reshape(8,len(te),16,75)[:,:,SM[:,0]==1,:].sum(axis=(2,3));dec=prob>prior
    for j in [3,7]:
        b=j-3;assert np.max(abs(prob[j]-prob[b]))<1e-12
        close=abs(prob[j]-prior)<=1e-12;dec[j,close]=dec[b,close];assert np.array_equal(dec[j],dec[b])
    rng=np.random.default_rng(20261227);ix=((rng.integers(0,len(y),size=(1000,math.ceil(len(y)/30)))[:,:,None]+np.arange(30))%len(y)).reshape(1000,-1)[:,:len(y)];yb=lb[ix]
    def ba(ok):return float((ok[lb==0].mean()+ok[lb==1].mean())/2)
    result=[]
    for j,n in enumerate([a+"-"+b for a in ["ROOT","CONDITION"] for b in ["PRODUCT","MASK","JOINT","SIGNLOCK"]]):
        delta=nll[4]-nll[j];diff=(dec[j]==lb).astype(int)-(dec[4]==lb).astype(int);b=diff[ix];ds=((b*(yb==0)).sum(axis=1)/(yb==0).sum(axis=1)+(b*(yb==1)).sum(axis=1)/(yb==1).sum(axis=1))/2
        result.append(dict(name=n,top=float((top[j]==y).mean()),nll=float(nll[j].mean()),nll_gain=float(delta.mean()),nll_lower=float(np.sort(delta[ix].mean(axis=1))[50]),illegalMass=float(pred[j][:,~M.ravel()].sum()/len(y)),illegalTop=int((~M.ravel()[top[j]]).sum()),btc_ba=ba(dec[j]==lb),btc_delta=ba(diff),btc_lower=float(np.sort(ds)[50]),btc_flips=int((dec[j]!=dec[4]).sum())))
    return dict(fixtures="PASS",hashes=HASHES,trim=trim,train=len(tr),test=len(te),legal=int(M.sum()),states=1200,results=result)
if __name__=="__main__":
    assert len(sys.argv)==7
    print(json.dumps(run(sys.argv[1:]),sort_keys=True,indent=2))

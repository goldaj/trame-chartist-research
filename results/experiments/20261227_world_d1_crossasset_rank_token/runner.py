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


PAIRS=list(combinations(range(4),2));ST=sorted({w for k in range(1,5) for w in product(range(k),repeat=4) if set(w)==set(range(k))})
def cmpv(w):return tuple(2 if w[a]>w[b] else 0 if w[a]<w[b] else 1 for a,b in PAIRS)
ALL=list(product(range(3),repeat=6));MAP={cmpv(w):j for j,w in enumerate(ST)};V=np.array(ALL);MASK=np.array([v in MAP for v in ALL]);assert len(ST)==75 and len(MAP)==75 and MASK.sum()==75
def state(rs):return cmpv(rs)
def norm(a):return a/a.sum()
def run(roots):
    ts,d,trim=read(roots);c=d[:,:,0];v=d[:,:,3];rs=[None]+[[c[g,t]/c[g,t-1] for g in range(4)] for t in range(1,len(ts))]
    data=[];miss=0
    for t in range(2,len(ts)-1):
        if np.min(v[:,t-2:t+1])<=0:miss+=1;continue
        a,b,z=rs[t],rs[t-1],rs[t+1];rank=sum(x<a[0] for x in a[1:]);lag=sum(x<b[0] for x in b[1:]);token=ALL.index(state(z));assert MASK[token]
        data.append((ts[t+1],int(a[0]>1),rank,lag,token,int(z[0]>1)))
    cut=int(dt.datetime(2020,1,1,tzinfo=dt.timezone.utc).timestamp());tr=np.array([x for x in data if x[0]<cut]);te=np.array([x for x in data if x[0]>=cut]);Y=tr[:,4];E=te[:,2];y=te[:,4];lb=te[:,5];root=np.bincount(Y,minlength=729);cond=np.array([np.bincount(Y[tr[:,2]==j],minlength=729) for j in range(4)])
    def prod(c):
        m=[norm(np.bincount(V[:,j],weights=c,minlength=3)+.5) for j in range(6)]
        return np.prod(np.array([m[j][V[:,j]] for j in range(6)]),axis=0)
    def joint(c):return norm(c+.5*MASK)
    rt=prod(root);table=np.array([[rt,norm(rt*MASK),joint(root),prod(cond[j]),norm(prod(cond[j])*MASK),joint(cond[j])] for j in range(4)])
    assert np.allclose(table.sum(axis=2),1) and np.all(table[:,[1,2,4,5]][:,:,~MASK]==0)
    pred=table[E].transpose(1,0,2);idx=np.arange(len(y));nll=-np.log(pred[:,idx,y]);top=pred.argmax(axis=2);names=["PRODUCT-ROOT","MASK-ROOT","JOINT-ROOT","PRODUCT-RANK","MASK-RANK","JOINT-RANK"]
    rng=np.random.default_rng(20261227);ix=((rng.integers(0,len(y),size=(1000,math.ceil(len(y)/30)))[:,:,None]+np.arange(30))%len(y)).reshape(1000,-1)[:,:len(y)]
    results=[]
    for j,n in enumerate(names):
        gain={}
        for b in [2,3]:
            delta=nll[b]-nll[j];gain[names[b]]=dict(mean=float(delta.mean()),lower=float(np.sort(delta[ix].mean(axis=1))[50]))
        results.append(dict(name=n,top=float((top[j]==y).mean()),nll=float(nll[j].mean()),impossible_mass=float(pred[j][:,~MASK].sum()/len(y)),impossible_top=int((~MASK[top[j]]).sum()),gains=gain))
    def keys(a):return [a[:,1],a[:,2],4*a[:,1]+a[:,2],4*a[:,1]+a[:,3]]
    dec=[];yt=tr[:,5];yk=lb[ix]
    for j,(a,b,k) in enumerate(zip(keys(tr),keys(te),[2,4,8,8])):
        f=np.array([np.bincount(a[yt==g],minlength=k)+.5 for g in [0,1]]);f/=f.sum(axis=1,keepdims=True);dec.append(f[1,b]>f[0,b])
    def ba(z):return float((z[lb==1].mean()+z[lb==0].mean())/2)
    dresult=[]
    for n,p in zip(["LAST","RANK","LAST-RANK","LAST-LAG-RANK"],dec):
        d=(p==lb).astype(int)-(dec[0]==lb).astype(int);b=d[ix];s=((b*(yk==0)).sum(axis=1)/(yk==0).sum(axis=1)+(b*(yk==1)).sum(axis=1)/(yk==1).sum(axis=1))/2
        dresult.append(dict(name=n,ba=ba(p==lb),delta=ba(d),lower=float(np.sort(s)[50]),flips=int((p!=dec[0]).sum()),repairs=int((d==1).sum()),harms=int((d==-1).sum())))
    return dict(fixtures="PASS",hashes=HASHES,trim=trim,train=len(tr),test=len(te),legal=75,observed_train=len(set(Y)),observed_test=len(set(y)),tied_test=int(sum(len(set(ST[MAP[ALL[j]]]))<4 for j in y)),excluded_volume=miss,joint=results,direction=dresult)
if __name__=="__main__":
    assert len(sys.argv)==7
    print(json.dumps(run(sys.argv[1:]),sort_keys=True,indent=2))

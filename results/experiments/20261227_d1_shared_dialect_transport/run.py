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

def state(d,t):
    v=d[:,3];c=d[:,0];r=np.log(c[t]/c[t-1]);h=np.abs(np.log(c[t-30:t]/c[t-31:t-1]))
    return 8*int(r>0)+4*int(c[t]>c[t-3])+2*int(abs(r)>=np.median(h))+int(v[t]>=np.median(v[t-30:t]))
def met(y,pred):
    n=np.bincount(y,minlength=2);k=np.bincount(y,weights=(pred==y),minlength=2)
    return {"n":int(len(y)),"labels":n.tolist(),"correct":k.astype(int).tolist(),"ba":float(np.mean(k/n)),"acc":float(np.mean(pred==y))}
def fit(x,y):
    prior=float(np.mean(y));n=np.bincount(x,minlength=16);k=np.bincount(x,weights=y,minlength=16)
    return np.where(n>=20,(k+1)/(n+2),prior),prior
def run(roots):
    ts,d,trim=read(roots)
    fixture=np.array([[float(1+i**2),0,0,float(i+1)] for i in range(40)]);f=state(fixture,35);q=fixture.copy();q[:,0]*=2;q[:,3]*=4;assert state(q,35)==f;q[36:]*=100;assert state(q,35)==f
    rows=[];missing=0
    for t in range(31,len(ts)-1):
        if np.min(d[:,t-31:t+1,3])<=0:missing+=1;continue
        rows.append((ts[t+1],[state(d[i],t) for i in range(4)],(d[:,t+1,0]>d[:,t,0]).astype(int)))
    cut=int(dt.datetime(2020,1,1,tzinfo=dt.timezone.utc).timestamp());tr=[r for r in rows if r[0]<cut];te=[r for r in rows if r[0]>=cut]
    tx=np.array([r[1] for r in tr]);ty=np.array([r[2] for r in tr]);ex=np.array([r[1] for r in te]);ey=np.array([r[2] for r in te]);assert len(te)==731
    state_=20261227
    def rand():
        nonlocal state_
        state_^=(state_<<13)&0xffffffff;state_^=state_>>17;state_^=(state_<<5)&0xffffffff;state_&=0xffffffff
        return state_/4294967296
    samples=[]
    for _ in range(1000):
        v=[]
        while len(v)<len(te):
            a=int(rand()*len(te));v.extend((a+np.arange(30))%len(te))
        samples.append(v[:len(te)])
    ix=np.array(samples,dtype=np.int32);out=[]
    for g,asset in enumerate(["BTC","ETH","XRP","LTC"]):
        others=[i for i in range(4) if i!=g];r=np.arange(len(tr));mt=np.array(others)[r%3]
        f0,p0=fit(tx[:,g],ty[:,g]);f1,p1=fit(tx.ravel(),ty.ravel());f2,p2=fit(tx[:,others].ravel(),ty[:,others].ravel());f3,p3=fit(tx[r,mt],ty[r,mt])
        assert len(tx[r,mt])==len(tr)
        x=ex[:,g];y=ey[:,g];preds=[f0[x]>p0,f1[x]>p1,f2[x]>p2,f3[x]>p3,((f0[x]-p0)+(f2[x]-p2))/2>0];bp=preds[0];bm=met(y,bp);yb=y[ix];n0=(yb==0).sum(axis=1);n1=(yb==1).sum(axis=1);year=np.array([dt.datetime.fromtimestamp(r[0],tz=dt.timezone.utc).year for r in te]);arms=[]
        for name,p in zip(["NATIVE","POOL","EX","MATCH","MIX"],preds):
            m=met(y,p);diff=(p==y).astype(int)-(bp==y).astype(int);delta=diff[ix];ds=((delta*(yb==0)).sum(axis=1)/n0+(delta*(yb==1)).sum(axis=1)/n1)/2
            arms.append({"name":name,"scores":m,"years":[met(y[year==k],p[year==k]) for k in (2020,2021)],"delta":m["ba"]-bm["ba"],"repairs":int((diff==1).sum()),"harms":int((diff==-1).sum()),"lower":float(np.sort(ds)[49])})
        out.append({"asset":asset,"label_sha256":hashlib.sha256("\n".join(f"{r[0]}:{v}" for r,v in zip(te,y)).encode()).hexdigest(),"arms":arms})
    return {"fixtures":"PASS","train_dates":len(tr),"monitor_dates":len(te),"excluded_volume":missing,"trim":trim,"hashes":HASHES,"results":out}
if __name__=="__main__":
    assert len(sys.argv)==7
    print(json.dumps(run(sys.argv[1:]),sort_keys=True,indent=2))


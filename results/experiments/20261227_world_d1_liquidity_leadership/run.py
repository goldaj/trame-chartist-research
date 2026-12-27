"""World leadership pilot. Arguments: BTC 2018/19, BTC 2020/21, ETH 2018/19, ETH 2020/21, XRP, LTC directories."""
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
def choice(z,a,prev_a):
    return int(np.argmax(a)),int(np.argmax(np.abs(z))),int(np.argmax(prev_a))
def feature(d,t):
    c=d[:,:,0];v=d[:,:,3]
    if np.min(v[0,t-32:t+1])<=0 or np.min(v[1:,t-32:t])<=0:return None
    r=np.log(c[:,1:]/c[:,:-1])
    j=t-1;med=np.median(np.abs(r[1:,j-31:j-1]),axis=1)
    # r[k] is return ending at k+1: preceding ends j-30..j-1; current r[j-1].
    z=np.clip(r[1:,j-1]/np.maximum(med,1e-8),-8,8)
    a=np.clip(np.log(v[1:,j]/np.median(v[1:,j-30:j],axis=1)),-8,8)
    prev_a=np.clip(np.log(v[1:,j-1]/np.median(v[1:,j-31:j-1],axis=1)),-8,8)
    base=np.array([r[0,t-1],np.log(c[0,t]/c[0,t-3]),np.log(c[0,t]/c[0,t-7]),np.mean(np.log(d[0,t-6:t+1,1]/d[0,t-6:t+1,2])),np.log(v[0,t]/np.median(v[0,t-30:t]))])
    m=float(np.median(z));breadth=np.r_[base,np.mean(z>0),m]
    leader,ret,lag=choice(z,a,prev_a)
    def pair(k):return np.array([z[k],z[k]-m])
    return [base,breadth,np.r_[breadth,pair(leader)],np.r_[breadth,pair(ret)],np.r_[breadth,pair(lag)],np.r_[breadth,pair(leader),pair(ret)]],(leader,ret,lag)
def met(y,pred,p):
    n=np.bincount(y,minlength=2);k=np.bincount(y,weights=(pred==y),minlength=2)
    return {"n":int(len(y)),"labels":n.tolist(),"correct":k.astype(int).tolist(),"ba":float(np.mean(k/n)),"acc":float(np.mean(pred==y)),"logloss":float(np.mean(-y*np.log(p)-(1-y)*np.log1p(-p)))}
def run(roots):
    ts,d,trim=read(roots);assert choice(np.array([1,-3,2]),np.array([3,1,2]),np.array([0,2,1]))==(0,1,1)
    t=400;f=feature(d,t);dd=d.copy();dd[1:,t:,:]*=2;dd[0,t+1:,:]*=3;g=feature(dd,t);assert f[1]==g[1] and all(np.array_equal(a,b) for a,b in zip(f[0],g[0]))
    rows=[];missing=0
    for t in range(32,len(ts)-1):
        f=feature(d[:,:t+1,:],t)
        if f is None:missing+=1;continue
        rows.append((ts[t+1],int(d[0,t+1,0]>d[0,t,0]),f[0],f[1]))
    cut=int(dt.datetime(2020,1,1,tzinfo=dt.timezone.utc).timestamp());tr=[r for r in rows if r[0]<cut];te=[r for r in rows if r[0]>=cut]
    ey=np.array([r[1] for r in te]);ty=np.array([r[1] for r in tr]);n=np.bincount(ty,minlength=2);weight=.5/n[ty];assert len(te)>700
    state=20261227
    def rand():
        nonlocal state
        state^=(state<<13)&0xffffffff;state^=state>>17;state^=(state<<5)&0xffffffff;state&=0xffffffff
        return state/4294967296
    samples=[]
    for _ in range(1000):
        v=[]
        while len(v)<len(ey):
            a=int(rand()*len(ey));v.extend((a+np.arange(30))%len(ey))
        samples.append(v[:len(ey)])
    ix=np.array(samples,dtype=np.int32);yb=ey[ix];n0=(yb==0).sum(axis=1);n1=(yb==1).sum(axis=1);out=[]
    for j,name in enumerate(["BASE","BREADTH","VOL","RET","LAG","ALL"]):
        x=np.array([r[2][j] for r in tr]);xe=np.array([r[2][j] for r in te]);mu=x.mean(axis=0);sd=x.std(axis=0);sd[sd==0]=1;x=(x-mu)/sd;xe=(xe-mu)/sd;w=np.zeros(x.shape[1]);b=0.
        assert np.isfinite(x).all() and np.isfinite(xe).all()
        for _ in range(700):
            p=1/(1+np.exp(-np.clip(x@w+b,-40,40)));e=(p-ty)*weight;b-=.15*e.sum();w-=.15*(x.T@e+.005*w)
        logit=xe@w+b;p=1/(1+np.exp(-np.clip(logit,-40,40)));pred=(logit>0).astype(int);m=met(ey,pred,p);both=[]
        for ref in out[:2]:
            diff=(pred==ey).astype(int)-(ref["pred"]==ey).astype(int);delta=diff[ix];ds=((delta*(yb==0)).sum(axis=1)/n0+(delta*(yb==1)).sum(axis=1)/n1)/2
            both.append({"versus":ref["name"],"delta":m["ba"]-ref["scores"]["ba"],"repairs":int((diff==1).sum()),"harms":int((diff==-1).sum()),"lower":float(np.sort(ds)[49])})
        year=np.array([dt.datetime.fromtimestamp(r[0],tz=dt.timezone.utc).year for r in te]);out.append({"name":name,"scores":m,"years":[met(ey[year==y],pred[year==y],p[year==y]) for y in (2020,2021)],"contrasts":both,"pred":pred})
    leaders=np.array([r[3] for r in te])
    for a in out:del a["pred"]
    return {"fixtures":"PASS","train":len(tr),"monitor":len(te),"excluded_volume":missing,"trim":trim,"hashes":HASHES,"leaders":{k:np.bincount(leaders[:,i],minlength=3).tolist() for i,k in enumerate(["VOL","RET","LAG"])},"cohort_sha256":hashlib.sha256("\n".join(f"{r[0]}:{r[1]}" for r in te).encode()).hexdigest(),"results":out}
if __name__=="__main__":
    assert len(sys.argv)==7
    print(json.dumps(run(sys.argv[1:]),sort_keys=True,indent=2))

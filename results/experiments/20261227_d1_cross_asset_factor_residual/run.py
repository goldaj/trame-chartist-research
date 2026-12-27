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

def norm(c,t):
    r=np.log(c[t]/c[t-1]);h=np.abs(np.log(c[t-30:t]/c[t-31:t-1]));m=np.median(h);return float(r/m) if m>0 else None
def features(c,t):
    b=norm(c[0],t);v=[norm(c[i],t-1) for i in range(1,4)];lag=[norm(c[i],t-8) for i in range(1,4)]
    if b is None or any(x is None for x in v+lag):return None
    last=int(c[0,t]>c[0,t-1]);f=np.median(v);r=b-f;disp=max(v)-min(v);fl=np.median(lag);rl=b-fl
    ff=last*2+int(f>0);rr=last*2+int(r>0);both=ff*2+int(r>0)
    return [last,ff,rr,both,both*2+int(disp>=2),(last*2+int(fl>0))*2+int(rl>0)]
def met(y,pred):
    n=np.bincount(y,minlength=2);k=np.bincount(y,weights=(pred==y),minlength=2)
    return {"n":int(len(y)),"labels":n.tolist(),"correct":k.astype(int).tolist(),"ba":float(np.mean(k/n)),"acc":float(np.mean(pred==y))}
def run(roots):
    ts,d,trim=read(roots);c=d[:,:,0];x=np.array([[float(1+(j+i)**2) for j in range(45)] for i in range(4)]);f=features(x,39);q=x.copy();q*=np.array([2,4,8,16])[:,None];assert features(q,39)==f;q[1:,39:]*=100;q[0,40:]*=100;assert features(q,39)==f
    rows=[];missing=0
    for t in range(39,len(ts)-1):
        f=features(c,t)
        if f is None:missing+=1;continue
        rows.append((ts[t+1],int(c[0,t+1]>c[0,t]),f))
    cut=int(dt.datetime(2020,1,1,tzinfo=dt.timezone.utc).timestamp());tr=[r for r in rows if r[0]<cut];te=[r for r in rows if r[0]>=cut];x=np.array([r[2] for r in tr]);xe=np.array([r[2] for r in te]);y=np.array([r[1] for r in tr]);ev=np.array([r[1] for r in te]);year=np.array([dt.datetime.fromtimestamp(r[0],tz=dt.timezone.utc).year for r in te]);prior=float(y.mean());state=20261227
    def rand():
        nonlocal state
        state^=(state<<13)&0xffffffff;state^=state>>17;state^=(state<<5)&0xffffffff;state&=0xffffffff
        return state/4294967296
    samples=[]
    for _ in range(1000):
        s=[]
        while len(s)<len(te):
            a=int(rand()*len(te));s.extend((a+np.arange(30))%len(te))
        samples.append(s[:len(te)])
    ix=np.array(samples,dtype=np.int32);yb=ev[ix];n0=(yb==0).sum(axis=1);n1=(yb==1).sum(axis=1)
    names=["LAST","FACTOR","RESID","BOTH","DISP","LAG"];preds=[];fb=[]
    for j,k in enumerate([2,4,4,8,16,8]):
        n=np.bincount(x[:,j],minlength=k);w=np.bincount(x[:,j],weights=y,minlength=k);q=(w+1)/(n+2);valid=n[xe[:,j]]>=20;prob=np.where(valid,q[xe[:,j]],prior if j==0 else p0)
        if j==0:p0=prob
        preds.append(prob>prior);fb.append(int((~valid).sum()))
    result=[]
    for j,p in enumerate(preds):
        m=met(ev,p);vs={}
        for bi in [0,1]:
            bp=preds[bi];d=(p==ev).astype(int)-(bp==ev).astype(int);delta=d[ix];s=((delta*(yb==0)).sum(axis=1)/n0+(delta*(yb==1)).sum(axis=1)/n1)/2
            vs[names[bi]]={"delta":m["ba"]-met(ev,bp)["ba"],"lower":float(np.sort(s)[49]),"repairs":int((d==1).sum()),"harms":int((d==-1).sum()),"flips":int((p!=bp).sum())}
        result.append({"name":names[j],"scores":m,"years":[met(ev[year==k],p[year==k]) for k in (2020,2021)],"fallback":fb[j],"vs":vs})
    return {"fixtures":"PASS","train_dates":len(y),"monitor_dates":len(ev),"excluded_zero_median":missing,"trim":trim,"hashes":HASHES,"results":result}
if __name__=="__main__":
    assert len(sys.argv)==7
    print(json.dumps(run(sys.argv[1:]),sort_keys=True,indent=2))


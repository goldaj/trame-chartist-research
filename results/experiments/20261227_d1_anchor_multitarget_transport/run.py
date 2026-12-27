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

def components(c,t):
    b=np.log(c[t-1:t+1]);a=b[:,1:].mean(axis=1);z=b[:,0]-a;da=a[1]-a[0];dz=z[1]-z[0];r=b[1,0]-b[0,0];assert abs(r-da-dz)<1e-12
    return da,dz
def features(c,t):
    da,dz=components(c,t);pa,pz=components(c,t-1);last=int(c[t,0]>c[t-1,0]);a=int(da>1e-12);z=int(dz>1e-12);cross=2*last+a;dom=int(abs(dz)>abs(da));lag=int(abs(pz)>abs(pa))
    return [last,a,z,cross,2*cross+dom,2*cross+lag],dom
def met(y,pred):
    n=np.bincount(y,minlength=2);k=np.bincount(y,weights=(pred==y),minlength=2)
    return {"n":int(len(y)),"labels":n.tolist(),"correct":k.astype(int).tolist(),"ba":float(np.mean(k/n)),"acc":float(np.mean(pred==y))}
def run(roots):
    ts,d,trim=read(roots);c=np.array([[10,11,9],[12,13,10],[11,12,10],[12,14,9]],dtype=float);f=features(c,2);assert features(c*2,2)==f;c[3]*=100;assert features(c,2)==f
    rows=[];cut=int(dt.datetime(2020,1,1,tzinfo=dt.timezone.utc).timestamp())
    for i,asset in enumerate(["BTC","ETH","XRP","LTC"]):
        c=d[i,:,:3];rows.append([(ts[t+1],int(c[t+1,0]>c[t,0]),int(components(c,t+1)[0]>1e-12),*features(c,t)) for t in range(2,len(ts)-1)])
    out=[];nt=0;ne=0
    state=20261227
    def rand():
        nonlocal state
        state^=(state<<13)&0xffffffff;state^=state>>17;state^=(state<<5)&0xffffffff;state&=0xffffffff
        return state/4294967296
    samples=[]
    for _ in range(1000):
        s=[]
        while len(s)<731:
            a=int(rand()*731);s.extend((a+np.arange(30))%731)
        samples.append(s[:731])
    ix=np.array(samples,dtype=np.int32)
    for i,asset in enumerate(["BTC","ETH","XRP","LTC"]):
        tr=[r for r in rows[i] if r[0]<cut];te=[r for r in rows[i] if r[0]>=cut];assert len(te)==731
        nt=len(tr);ne=len(te);x=np.array([r[3] for r in tr]);xe=np.array([r[3] for r in te]);y=np.array([r[1] for r in tr]);ev=np.array([r[1] for r in te]);ay=np.array([r[2] for r in te]);dom=np.array([r[4] for r in te]);years=np.array([dt.datetime.fromtimestamp(r[0],tz=dt.timezone.utc).year for r in te]);prior=float(y.mean());yb=ev[ix];n0=(yb==0).sum(axis=1);n1=(yb==1).sum(axis=1)
        names=["LAST","ANCHOR","RESID","CROSS","DOM","LAG"];preds=[];fb=[]
        for j,k in enumerate([2,2,2,4,8,8]):
            n=np.bincount(x[:,j],minlength=k);w=np.bincount(x[:,j],weights=y,minlength=k);q=(w+1)/(n+2);valid=n[xe[:,j]]>=20;prob=np.where(valid,q[xe[:,j]],prior if j==0 else p0)
            if j==0:p0=prob
            preds.append(prob>prior);fb.append(int((~valid).sum()))
        result=[]
        for j,p in enumerate(preds):
            m=met(ev,p);bp=preds[0];diff=(p==ev).astype(int)-(bp==ev).astype(int);delta=diff[ix];s=((delta*(yb==0)).sum(axis=1)/n0+(delta*(yb==1)).sum(axis=1)/n1)/2
            result.append({"name":names[j],"scores":m,"years":[met(ev[years==k],p[years==k]) for k in (2020,2021)],"anchor_target_diagnostic":met(ay,p),"fallback":fb[j],"vs_LAST":{"delta":m["ba"]-met(ev,bp)["ba"],"lower":float(np.sort(s)[49]),"repairs":int((diff==1).sum()),"harms":int((diff==-1).sum()),"flips":int((p!=bp).sum())}})
        out.append({"asset":asset,"target_agreement":float(np.mean(ay==ev)),"dominance_by_label":[[int(((dom==k)&(ev==v)).sum()) for v in [0,1]] for k in [0,1]],"results":result})
    return {"fixtures":"PASS","train_dates":nt,"monitor_dates":ne,"trim":trim,"hashes":HASHES,"results":out}
if __name__=="__main__":
    assert len(sys.argv)==7
    print(json.dumps(run(sys.argv[1:]),sort_keys=True,indent=2))


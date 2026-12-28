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


def fit(x,y,k):
    f=np.stack([np.bincount(x[y==a],minlength=k)+4/k for a in range(2)]);f/=f.sum(axis=1,keepdims=True)
    return f[1]/(f[0]+f[1])


def run(roots):
    from copy import deepcopy
    ts,d,trim=read(roots);c=d[:,:,0];l=np.zeros((4,len(ts)),dtype=int);l[:,1:]=(c[:,1:]>c[:,:-1]).astype(int)
    valid=np.array([t for t in range(18,len(ts)-1) if ts[t+1]-ts[t-18]==19*86400]);out=[]
    stamp=lambda y,m:int(dt.datetime(y,m,1,tzinfo=dt.timezone.utc).timestamp())
    def init(d):return [np.zeros(d),np.zeros(d),0,0]
    def step(st,x,y,cap):
        sign=2*int(y)-1;t=min(cap,max(0.,1-sign*np.dot(st[0],x))/np.dot(x,x));st[0]+=t*sign*x;st[2]+=1;st[3]+=int(t>0);st[1]+=(st[0]-st[1])/st[2];return t
    fixtures=0
    for yy in (0,1):
        for cap in (.01,.05,.5,2):
            for x in map(np.array,([1.,0.],[0.,2.],[1.,1.],[-1.,1.])):
                st=init(2);t=step(st,x,yy,cap);assert abs(t-min(cap,1/np.dot(x,x)))<1e-12;assert abs(np.dot(st[0],x)*(2*yy-1)-t*np.dot(x,x))<1e-12;fixtures+=1
    for lo,hi in [(2019,2020),(2020,2022)]:
        tr=valid[ts[valid+1]<stamp(lo,1)];te=valid[(ts[valid+1]>=stamp(lo,1))&(ts[valid+1]<stamp(hi,1))]
        assert np.all(np.diff(ts[te+1])==86400)
        n=len(te);rng=np.random.default_rng(20261228+lo);ix=((rng.integers(0,n,size=(1000,math.ceil(n/30)))[:,:,None]+np.arange(30))%n).reshape(1000,-1)[:,:n]
        for g,asset in enumerate(["BTC","ETH","XRP","LTC"]):
            peers=[i for i in range(4) if i!=g];own=l[g];cnt=4*own+l[peers].sum(axis=0);yy=own[te+1];yt=own[tr+1];nc=np.bincount(yt,minlength=2);caps=.05*len(tr)/(2*nc)
            keys=np.eye(8)[cnt];lin=np.array([np.ones(len(ts)),2*own-1,2*(cnt%4)/3-1]).T
            lin/=np.linalg.norm(lin,axis=1,keepdims=True)
            fixedlast=fit(own[tr],yt,2)>.5;fixedcount=fit(cnt[tr],yt,8)>.5
            table=np.stack([np.bincount(cnt[tr][yt==a],minlength=8)+.5 for a in range(2)])
            s=init(8);a=init(3)
            for i,z in zip(tr,yt):step(s,keys[i],z,caps[z]);step(a,lin[i],z,caps[z])
            so=deepcopy(s);ao=deepcopy(a);dl=deepcopy(s);pending=None;preds=[]
            dec=lambda st,x,avg=False:int(np.dot(st[1 if avg else 0],x)>0)
            for i,z in zip(te,yy):
                x,b=keys[i],lin[i];p=table[:,cnt[i]]/table.sum(axis=1)
                preds.append([fixedlast[own[i]],fixedcount[cnt[i]],p[1]>p[0],dec(s,x),dec(so,x),dec(s,x,True),dec(so,x,True),dec(a,b),dec(ao,b),dec(dl,x)])
                table[z,cnt[i]]+=1;step(so,x,z,caps[z]);step(ao,b,z,caps[z])
                if pending is not None:step(dl,pending[0],pending[1],caps[pending[1]])
                pending=(x,z)
            ds=np.array(preds,dtype=int).T
            names=["LAST","COUNT","COUNT-ONLINE","PA-CELL-FROZEN","PA-CELL-ONLINE","AVG-CELL-FROZEN","AVG-CELL-ONLINE","PA-LINEAR-FROZEN","PA-LINEAR-ONLINE","PA-CELL-DELAY"]
            def ba(a):return float((a[yy==0].mean()+a[yy==1].mean())/2)
            def cmp(a,b):
                diff=(a==yy).astype(int)-(b==yy).astype(int);z=yy[ix];v=diff[ix];nn0=(z==0).sum(axis=1);nn1=(z==1).sum(axis=1);ok=(nn0>0)&(nn1>0);bb=.5*((v*(z==0)).sum(axis=1)[ok]/nn0[ok]+(v*(z==1)).sum(axis=1)[ok]/nn1[ok])
                return dict(delta=ba(diff),raw_delta=float(diff.mean()),lower=float(np.sort(bb)[int(.05*len(bb))]),repairs=[int(((diff==1)&(yy==cl)).sum()) for cl in (0,1)],harms=[int(((diff==-1)&(yy==cl)).sum()) for cl in (0,1)],flips=int((a!=b).sum()))
            out.append(dict(asset=asset,lo=lo,hi=hi,train=len(tr),test=n,classes=np.bincount(yy,minlength=2).tolist(),updates=[so[3]-s[3],ao[3]-a[3],dl[3]-s[3]],results=[dict(name=nm,ba=ba(ds[i]==yy),raw=float((ds[i]==yy).mean()),vsLAST=cmp(ds[i],ds[0]),vsCOUNT=cmp(ds[i],ds[1]),vsFrozen=cmp(ds[i],ds[3] if i in (3,4,9) else 5 if i in (5,6) else 7 if i in (7,8) else 1)) for i,nm in enumerate(names)]))
    return dict(fixtures=fixtures,hashes=HASHES,trim=trim,windows=out)
if __name__=="__main__":print(json.dumps(run(sys.argv[1:]),sort_keys=True,indent=2))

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


def fields(w):
    a=b=0.;ia=ja=ib=jb=0
    for i in range(8):
        for j in range(i+1,9):
            v=w[j]-w[i]
            if v>a:a=v;ia=i;ja=j
            if -v>b:b=-v;ib=i;jb=j
    dom=int(np.sign(a-b)+1);order=int(np.sign(ja-jb)+1);rel=1 if not a or not b else 0 if ja<ib else 2 if jb<ia else 1
    return (a,b,ia,ja,ib,jb,dom,order,rel,int(np.sign(w[8]-w[0])+1))
def fixtures():
    for k in range(256):
        w=np.r_[0,np.cumsum([1 if (k>>i)&1 else -1 for i in range(8)])]
        a=fields(w);b=fields(-w);c=fields(3*w+2)
        assert a[0]==b[1] and a[1]==b[0] and a[2:4]==b[4:6] and a[4:6]==b[2:4] and a[6]+b[6]==2 and a[7]+b[7]==2 and a[8]==b[8]==1
        assert c[0]==3*a[0] and c[1]==3*a[1] and c[2:]==a[2:]
        low=high=w[0];up=dn=0
        for v in w[1:]:
            up=max(up,v-low);dn=max(dn,high-v);low=min(low,v);high=max(high,v)
        assert (up,dn)==a[:2]
    return 256
def fit(x,y,k):
    f=np.stack([np.bincount(x[y==a],minlength=k)+4/k for a in range(2)]);f/=f.sum(axis=1,keepdims=True)
    return f[1]/(f[0]+f[1])


def run(roots):
    ts,d,trim=read(roots);c=d[:,:,0];v=d[:,:,3];l=np.zeros((4,len(ts)),dtype=int);l[:,1:]=(c[:,1:]>c[:,:-1]).astype(int)
    valid=np.array([t for t in range(9,len(ts)-1) if ts[t+1]-ts[t-9]==10*86400 and np.min(v[:,t-9:t+1])>0]);out=[]
    lc=np.log(c.astype(float));order=np.zeros_like(l);dom=np.zeros_like(l);rev=np.zeros_like(l);rel=0
    for g in range(4):
        for t in range(8,len(ts)):
            w=lc[g,t-8:t+1];a=fields(w);b=fields(np.r_[w[0],w[1:8][::-1],w[8]])
            assert a[8]==b[8]==1
            rel+=1;order[g,t]=a[7]-1;dom[g,t]=a[6]-1;rev[g,t]=b[7]-1

    stamp=lambda y,m:int(dt.datetime(y,m,1,tzinfo=dt.timezone.utc).timestamp())
    tr=valid[ts[valid+1]<stamp(2019,1)];cal=valid[(ts[valid+1]>=stamp(2019,1))&(ts[valid+1]<stamp(2020,1))];te=valid[(ts[valid+1]>=stamp(2020,1))&(ts[valid+1]<stamp(2022,1))]
    own=l[0];cnt=4*own+l[1:].sum(axis=0);peer=7*own+order[1:].sum(axis=0)+3
    states=[np.zeros_like(own),cnt,peer,14*cnt+peer];names=["GLOBAL","COUNTSTATE","ORDERSTATE","JOINTSTATE"]
    def predict(q,t):
        yt=own[q+1]
        return fit(cnt[q],yt,8)[cnt[t]]>.5,fit(peer[q],yt,14)[peer[t]]>.5
    def ba(a,y):
        return float((a[y==0].mean()+a[y==1].mean())/2)
    def gates(st,a,b,y,min_n):
        diff=(b==y).astype(int)-(a==y).astype(int)
        weights=np.where(y==0,1/(2*(y==0).sum()),1/(2*(y==1).sum()))
        cells=set()
        for k in sorted(set(st)):
            mask=(st==k)&(a!=b)
            if int(mask.sum())>=min_n and float((diff[mask]*weights[mask]).sum())>0:cells.add(int(k))
        return cells
    ca,cb=predict(tr,cal);cy=own[cal+1]
    cal_ba=[ba(ca==cy,cy),ba(cb==cy,cy)]
    assert np.allclose(cal_ba,[0.5196838562327203,0.5296459911047001],atol=1e-12,rtol=0)
    rules=[gates(s[cal],ca,cb,cy,12) for s in states];best=int(cal_ba[1]>cal_ba[0])
    y=own[te+1];rng=np.random.default_rng(20261228);n=len(te);assert np.all(np.diff(ts[te+1])==86400)
    ix=((rng.integers(0,n,(1000,math.ceil(n/30),1))+np.arange(30)[None,None,:])%n).reshape(1000,-1)[:,:n]
    def cmp(a,b):
        diff=(a==y).astype(int)-(b==y).astype(int);yy=y[ix];dd=diff[ix];nn0=(yy==0).sum(axis=1);nn1=(yy==1).sum(axis=1);ok=(nn0>0)&(nn1>0);bb=.5*((dd*(yy==0)).sum(axis=1)[ok]/nn0[ok]+(dd*(yy==1)).sum(axis=1)[ok]/nn1[ok])
        return dict(delta=ba(diff,y),lower=float(np.sort(bb)[int(.05*len(bb))]),repairs=[int(((diff==1)&(y==k)).sum()) for k in (0,1)],harms=[int(((diff==-1)&(y==k)).sum()) for k in (0,1)],flips=int((a!=b).sum()))
    result=[]
    for menu,q in [("FIXED",tr),("REFIT",np.r_[tr,cal])]:
        a,b=predict(q,te);causal=[("COUNT",a),("PEER",b)];expo=[];oracle=[]
        for name,s,cells in zip(names,states,rules):
            mask=np.isin(s[te],list(cells));dec=np.where(mask,b,a)
            causal.append(("ROUTE-"+name,dec))
            expo.append(dict(name=name,cal_cells=len(cells),test_cells=len(set(s[te][mask])),selected=int(mask.sum()),changed=int((dec!=a).sum())))
            oc=gates(s[te],a,b,y,0);odec=np.where(np.isin(s[te],list(oc)),b,a);oracle.append(("ORACLE-"+name,odec))
        causal.append(("CAL-BEST",b if best else a))
        ideal=np.where(b==y,b,a);oracle.append(("ORACLE-ORIGIN",ideal))
        r=[dict(name=name,ba=ba(dec==y,y),vsCOUNT=cmp(dec,a)) for name,dec in causal+oracle]
        assert all(z["ba"]<=r[-1]["ba"]+1e-12 for z in r)
        assert abs(r[7]["ba"]-max(r[0]["ba"],r[1]["ba"]))<1e-12 and r[10]["ba"]+1e-12>=max(r[8]["ba"],r[9]["ba"])
        if menu=="REFIT":assert abs(r[0]["ba"]-0.5901051805574419)<1e-12 and abs(r[1]["ba"]-0.5902636304646355)<1e-12
        result.append(dict(menu=menu,train=len(q),routes=expo,results=r))
    return dict(fixtures=fixtures(),rel_constant=rel,hashes=HASHES,trim=trim,cal_n=len(cal),cal_ba=cal_ba,cal_disagree=int((ca!=cb).sum()),test_n=len(te),test_classes=[int((y==k).sum()) for k in (0,1)],menus=result)
if __name__=="__main__":print(json.dumps(run(sys.argv[1:]),sort_keys=True,indent=2))

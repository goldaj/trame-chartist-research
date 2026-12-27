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


B=((np.arange(16)[:,None]>>np.arange(3,-1,-1))&1)
def enc(x):return x@np.array([8,4,2,1])
def norm(x):return x/x.sum()
def chain(tab,order,pair=False,compatible=False):
    out=[]
    for z in B:
        p=1.;prefix=[]
        for j in order:
            mask=np.ones(16,bool)
            for k in (prefix[-1:] if pair else prefix):mask&=B[:,k]==z[k]
            # compatible Dirichlet with alpha .5 on each full word
            a=.5*mask.sum()/2 if compatible else .5
            den=tab[mask].sum()+2*a;num=tab[mask&(B[:,j]==z[j])].sum()+a
            p*=num/den;prefix.append(j)
        out.append(p)
    return np.array(out)

def product(p):return np.prod(np.where(B,p,1-p),axis=1)
def ipf(q,target):
    q=q.copy()
    for i in range(1000):
        for j in range(4):
            mask=B[:,j]==1;m=q[mask].sum();q[mask]*=target[j]/m;q[~mask]*=(1-target[j])/(1-m)
        if np.max(np.abs(q@B-target))<1e-10:
            assert np.isclose(q.sum(),1,atol=1e-12)
            return q,i+1
    raise AssertionError("IPF convergence")
def run(roots):
    ts,d,trim=read(roots)
    q=norm(np.arange(16)+1.);same,it=ipf(q,q@B);assert np.allclose(q,same,atol=1e-13)
    target=np.array([.25,.4,.7,.8]);f,it=ipf(q,target);assert np.max(np.abs(f@B-target))<1e-10
    for i in [0,1,2,3]:
        a=4*i;u=f[a:a+4];v=q[a:a+4];assert np.isclose(u[0]*u[3]/(u[1]*u[2]),v[0]*v[3]/(v[1]*v[2]),rtol=1e-12)
    z,it=ipf(product(np.array([.1,.2,.3,.4])),target);assert np.allclose(z,product(target),atol=1e-10)
    rows=[]
    for t in range(1,len(ts)-1):
        if np.min(d[:,t-1:t+1,3])<=0:continue
        rows.append((ts[t+1],(d[:,t,0]>d[:,t-1,0]).astype(int),(d[:,t+1,0]>d[:,t,0]).astype(int)))
    cut=int(dt.datetime(2020,1,1,tzinfo=dt.timezone.utc).timestamp());tr=[x for x in rows if x[0]<cut];te=[x for x in rows if x[0]>=cut];assert len(tr)==728 and len(te)==731
    X=np.array([r[1] for r in tr]);Y=np.array([r[2] for r in tr]);E=np.array([r[1] for r in te]);YT=np.array([r[2] for r in te]);xs=enc(X);ys=enc(Y);es=enc(E);yt=enc(YT);prior=Y.mean(axis=0)
    root=np.bincount(ys,minlength=16);pair=np.array([np.bincount(ys[xs==j],minlength=16) for j in range(16)]);rootp=norm(root+.5)
    def own(z):
        return np.array([(Y[X[:,j]==z[j],j].sum()+.5)/((X[:,j]==z[j]).sum()+1) for j in range(4)])
    ownm=np.array([own(z) for z in B]);worldm=(pair@B+.5)/(pair.sum(axis=1,keepdims=True)+1)
    names=["ROOT","OWN","JOINT-WORLD","IPF-OWN","IPF-WORLD","ONLINE-ROOT","ONLINE-IPF-OWN"];out=[];online=root.copy();its=[];errs=[]
    for i,k in enumerate(es):
        a,ia=ipf(rootp,ownm[k]);b,ib=ipf(rootp,worldm[k]);onlinep=norm(online+.5);c,ic=ipf(onlinep,ownm[k]);its.extend([ia,ib,ic]);errs.extend([np.max(abs(a@B-ownm[k])),np.max(abs(b@B-worldm[k])),np.max(abs(c@B-ownm[k]))])
        out.append([rootp,product(ownm[k]),norm(pair[k]+.5),a,b,onlinep,c])
        online[yt[i]]+=1
    pred=np.array(out).transpose(1,0,2);assert np.allclose(pred.sum(axis=2),1,atol=1e-12)
    prob=pred@B;dec=prob>prior[None,None,:]
    for j in [3,6]:
        close=np.abs(prob[j]-prior)<=1e-9;dec[j][close]=dec[1][close];assert np.array_equal(dec[j],dec[1]),"projection decision"
    idx=np.arange(len(te));nll=-np.log(pred[:,idx,yt]);ml=-np.log(np.where(YT[None,:,:],prob,1-prob)).sum(axis=2);dep=nll-ml;top=pred.argmax(axis=2)==yt;brier=((pred-np.eye(16)[yt][None,:,:])**2).sum(axis=2)
    assert np.max(abs(dep[1]))<1e-12
    rng=np.random.default_rng(20261227);ix=((rng.integers(0,len(te),size=(1000,math.ceil(len(te)/30)))[:,:,None]+np.arange(30))%len(te)).reshape(1000,-1)[:,:len(te)]
    year=np.array([dt.datetime.fromtimestamp(r[0],tz=dt.timezone.utc).year for r in te])
    def ba(ok,y):return float(np.mean([ok[y==a].mean() for a in [0,1]]))
    results=[]
    for j,n in enumerate(names):
        gains={}
        for b in [0,1]:
            delta=nll[b]-nll[j];gains[names[b]]=dict(mean=float(delta.mean()),lower=float(np.sort(delta[ix].mean(axis=1))[50]))
        results.append(dict(name=n,top=float(top[j].mean()),nll=float(nll[j].mean()),marginal_nll=float(ml[j].mean()),dependency=float(dep[j].mean()),brier=float(brier[j].mean()),gains=gains,assets=[dict(asset=a,ba=ba(dec[j,:,g]==YT[:,g],YT[:,g]),flips=int((dec[j,:,g]!=dec[1,:,g]).sum())) for g,a in enumerate(["BTC","ETH","XRP","LTC"])],year=[dict(year=k,nll=float(nll[j,year==k].mean()),top=float(top[j,year==k].mean())) for k in [2020,2021]]))
    return dict(fixtures="PASS",hashes=HASHES,trim=trim,train=len(tr),test=len(te),max_iterations=max(its),max_marginal_error=max(errs),results=results)
if __name__=="__main__":
    assert len(sys.argv)==7
    print(json.dumps(run(sys.argv[1:]),sort_keys=True,indent=2))

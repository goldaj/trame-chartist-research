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
def run(roots):
    ts,d,trim=read(roots)
    fixture=np.arange(16)+1
    for order in [[0,1,2,3],[3,2,1,0]]:
        assert np.allclose(chain(fixture,order,compatible=True),norm(fixture+.5),atol=1e-14)
        assert np.isclose(chain(fixture,order).sum(),1)
    rows=[];missing=0
    for t in range(1,len(ts)-1):
        if np.min(d[:,t-1:t+1,3])<=0:missing+=1;continue
        rows.append((ts[t+1],(d[:,t,0]>d[:,t-1,0]).astype(int),(d[:,t+1,0]>d[:,t,0]).astype(int)))
    cut=int(dt.datetime(2020,1,1,tzinfo=dt.timezone.utc).timestamp());tr=[x for x in rows if x[0]<cut];te=[x for x in rows if x[0]>=cut]
    X=np.array([r[1] for r in tr]);Y=np.array([r[2] for r in tr]);E=np.array([r[1] for r in te]);YT=np.array([r[2] for r in te]);xs=enc(X);ys=enc(Y);es=enc(E);yt=enc(YT);prior=Y.mean(axis=0)
    root=np.bincount(ys,minlength=16);pair=np.array([np.bincount(ys[xs==j],minlength=16) for j in range(16)])
    def product(p):return np.prod(np.where(B,p,1-p),axis=1)
    def cond(z,j):
        mask=X[:,j]==z[j];return (Y[mask,j].sum()+.5)/(mask.sum()+1)
    def dist(z):
        k=enc(z);tab=pair[k];p=(tab@B+.5)/(tab.sum()+1)
        return [product((Y.sum(axis=0)+.5)/(len(Y)+1)),norm(root+.5),product(np.array([cond(z,j) for j in range(4)])),product(p),norm(tab+.5),chain(tab,[0,1,2,3]),chain(tab,[3,2,1,0]),chain(tab,[0,1,2,3],pair=True)]
    names=["PRODUCT-ROOT","JOINT-ROOT","PRODUCT-OWN","PRODUCT-WORLD","JOINT-WORLD","CHAIN-FWD","CHAIN-REV","CHAIN-PAIR"]
    tab=np.array([dist(z) for z in B]);assert np.allclose(tab.sum(axis=2),1,atol=1e-12) and np.all(tab>0)
    pred=tab[es].transpose(1,0,2);probs=pred@B;dec=probs>prior[None,None,:];idx=np.arange(len(te));nll=-np.log(pred[:,idx,yt]);brier=((pred-np.eye(16)[yt][None,:,:])**2).sum(axis=2);top=pred.argmax(axis=2)==yt
    rng=np.random.default_rng(20261227);ix=((rng.integers(0,len(te),size=(1000,math.ceil(len(te)/30)))[:,:,None]+np.arange(30))%len(te)).reshape(1000,-1)[:,:len(te)]
    year=np.array([dt.datetime.fromtimestamp(r[0],tz=dt.timezone.utc).year for r in te]);base=2
    def ba(ok,y):return float(np.mean([ok[y==a].mean() for a in [0,1]]))
    results=[]
    for j,n in enumerate(names):
        delta=nll[base]-nll[j];diff=(dec[j]==YT).astype(int)-(dec[base]==YT).astype(int);b=YT[ix,0];d0=diff[ix,0];boot=((d0*(b==0)).sum(axis=1)/(b==0).sum(axis=1)+(d0*(b==1)).sum(axis=1)/(b==1).sum(axis=1))/2
        results.append(dict(name=n,top=float(top[j].mean()),nll=float(nll[j].mean()),brier=float(brier[j].mean()),nll_gain=float(delta.mean()),nll_lower=float(np.sort(delta[ix].mean(axis=1))[50]),btc_lower=float(np.sort(boot)[50]),assets=[dict(asset=a,ba=ba(dec[j,:,g]==YT[:,g],YT[:,g]),delta=ba(diff[:,g],YT[:,g]),repairs=int((diff[:,g]==1).sum()),harms=int((diff[:,g]==-1).sum()),flips=int((dec[j,:,g]!=dec[base,:,g]).sum())) for g,a in enumerate(["BTC","ETH","XRP","LTC"])],year=[dict(year=k,nll=float(nll[j,year==k].mean()),top=float(top[j,year==k].mean()),btc=ba(dec[j,year==k,0]==YT[year==k,0],YT[year==k,0])) for k in [2020,2021]]))
    return dict(fixtures="PASS",hashes=HASHES,trim=trim,train=len(tr),test=len(te),excluded_volume=missing,results=results)
if __name__=="__main__":
    assert len(sys.argv)==7
    print(json.dumps(run(sys.argv[1:]),sort_keys=True,indent=2))

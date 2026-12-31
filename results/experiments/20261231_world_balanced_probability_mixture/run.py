"""Prior-close ordinal projection across peers across four assets; frozen causal D1 study."""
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
                days.append(t);v.append([Fraction(row['close']),Fraction(row['high']),Fraction(row['low']),Fraction(row['open']),Fraction(row['volume'])])
        if i==0:ts=days
        else:assert ts==days
        vals.append(v)
    return np.array(ts),np.array(vals,dtype=object),trim


NAMES=["LAST","COUNT","ORIGIN-RANK","ORIGIN-RANK-LAG1","MIGRATION","MIGRATION-LAG1","OUTSIDE-CONTRAST","OUTSIDE-CONTRAST-LAG1"]
DISPLAY={}
SIZES=[2,8]+[10]*6
def BA(v,y):return .5*(v[...,y==0].mean(axis=-1)+v[...,y==1].mean(axis=-1))
def sg(x):return int(x>0)-int(x<0)
def ordinal(x,l,h):
    assert l<=h
    if x<l:return -2
    if x>h:return 2
    if l==h:return 0
    return -1 if 3*(x-l)<h-l else 1 if 3*(x-l)>2*(h-l) else 0
def project(p,c,l,h):
    a=ordinal(p,l,h);b=ordinal(c,l,h)
    return a,b-a,int(abs(a)==2)*sg(a)
def stats(a,P):
    M=lambda j:sorted(x[j] for x in P)[1]
    return (sg(a[0]-M(0)),sg(a[1]-M(1)),sg(a[2]-M(2)))
def codes(A,P):
    v=[stats(a,p) for a,p in zip(A,P)]
    return [sum(x[j] for x in v) for j in range(3)]
def cb(x):return 0 if x<=-3 else 1 if x<0 else 2 if not x else 3 if x<3 else 4
def scores(q,Z,i,g):
    s=int(q[g,i]>0);ps=[j for j in range(4) if j!=g]
    A=[tuple(Z[g,j]) for j in range(i-7,i+1)]
    P=[[tuple(Z[k,j]) for k in ps] for j in range(i-7,i+1)]
    L=[[tuple(Z[k,j]) for k in ps] for j in range(i-8,i)]
    u,v=codes(A,P),codes(A,L)
    return [s,4*s+sum(q[k,i]>0 for k in ps),*(5*s+cb(x) for j in range(3) for x in (u[j],v[j]))]
def fixture():
    n=0;diff=[0]*3
    for p,c,l,h in product(range(-2,3),repeat=4):
        if not l<=c<=h:continue
        a=project(p,c,l,h)
        assert a==project(3*p+5,3*c+5,3*l+5,3*h+5)
        assert project(-p,-c,-h,-l)==tuple(-x for x in a)
        n+=1
    m=0
    for v in product((-1,0,1),repeat=8):
        A=[project(x,v[(i+1)%8],-1,1) for i,x in enumerate(v)]
        P=[[project(2*v[(i+k)%8],v[(i+k+1)%8],-1,1) for k in (1,2,3)] for i in range(8)]
        a=codes(A,P);b=codes(A,P[1:]+P[:1])
        assert a==codes(A,[x[::-1] for x in P])
        assert a==codes(A[::-1],P[::-1])
        for j in range(3):diff[j]+=cb(a[j])!=cb(b[j])
        m+=1
    return dict(geometry=n,words=m,distinct=diff)
def run(roots):
    ts,d,trim=read(roots);assert all(x>0 for x in d[:,:,4].flat)
    stamp=lambda y,m=1:int(dt.datetime(y,m,1,tzinfo=dt.timezone.utc).timestamp())
    q=np.zeros(d.shape[:2],dtype=int);Z=np.zeros((*d.shape[:2],3),dtype=int)
    for g in range(4):
        for i in range(1,len(ts)):
            q[g,i]=sg(d[g,i,0]-d[g,i-1,0])
            Z[g,i]=project(d[g,i-1,0],d[g,i,0],d[g,i,2],d[g,i,1])
    ix=np.arange(32,len(ts)-1);T=ts[ix+1];tr=T<stamp(2018,7);extended=T<stamp(2019)
    Y=(d[:,ix+1,0]>d[:,ix,0]).astype(int)
    X=np.array([[scores(q,Z,i,g) for i in ix] for g in range(4)])
    assert tr.sum()==148 and extended.sum()==332
    pre=0
    for g in range(4):
        for j,i in enumerate(ix[::31]):
            assert list(X[g,j*31])==scores(q[:,:i+1],Z[:,:i+1],i,g);pre+=1
    def counts(x,y,k):
        return np.stack([np.bincount(x[y==b],minlength=k) for b in (0,1)])
    def model(f):
        k=f.shape[1];z=f+4/k;z=z/z.sum(axis=1,keepdims=True)
        return (z[1]>z[0]).astype(int),np.min(f,axis=0)>=5
    jj=[0,1,2,4]
    def static(mask,x,y):
        f=[counts(x[mask,j],y[mask],SIZES[j]) for j in jj]
        pred=[];base=None
        for k,j in enumerate(jj):
            m,s=model(f[k]);v=m[x[:,j]]
            if k==0:base=v.copy()
            pred.append(v if j<2 else np.where(s[x[:,j]],v,base))
        return pred
    def online(x,y,idx,override=None):
        f=[counts(x[extended,j],y[extended],SIZES[j]) for j in jj]
        pred=[[] for j in jj];support=[[] for j in jj];prob=[[] for j in jj]
        last=int(np.flatnonzero(extended)[-1]);assert last<idx[0]
        for i in idx:
            assert T[last]<T[i]
            base=None;baseProb=None
            for k,j in enumerate(jj):
                m,s=model(f[k]);c=x[i,j];ok=j<2 or s[c];v=int(m[c]) if ok else base
                f0=f[k]+4/f[k].shape[1];f0=f0/f0.sum(axis=1,keepdims=True)
                p=float(f0[1,c]/(f0[0,c]+f0[1,c])) if ok else baseProb
                if k==0:base=v;baseProb=p
                assert int(p>.5)==v
                pred[k].append(v);support[k].append(int(ok));prob[k].append(p)
            # update all only after scoring all four predictions at this origin
            label=int(y[i]) if override is None or i!=idx[0] else override
            for k,j in enumerate(jj):f[k][label,x[i,j]]+=1
            last=i
        return np.array(pred),np.array(support),np.array(prob)
    def mix(prob,y,eta):
        # Exponentially weight by class-balanced mean Brier on the last 90 labels only.
        n=len(y);out=[];weights=[]
        for i in range(n):
            if i<90 or eta==0: w=np.full(4,.25)
            else:
                Y0=y[i-90:i];d=(prob[:,i-90:i]-Y0)**2
                sc=.5*sum((d[:,Y0==v].sum(axis=1)+4*.25)/((Y0==v).sum()+4) for v in (0,1))
                w=np.exp(-eta*(sc-sc.min()));w/=w.sum()
            assert np.all(w>0) and abs(w.sum()-1)<1e-12
            out.append(float(np.dot(w,prob[:,i])));weights.append(w.tolist())
        return np.array(out),np.array(weights)
    policy=[0,2,8]
    output=[]
    for g,asset in enumerate(["BTC","ETH","XRP","LTC"]):
        y=Y[g];x=X[g];fixed=static(tr,x,y);ext=static(extended,x,y)
        dev=np.flatnonzero(~extended);on,sp,prob=online(x,y,dev)
        assert np.array_equal(on[:,0],np.array(ext)[:,dev[0]])
        alt,_,altp=online(x,y,dev[:1],override=1-int(y[dev[0]]));assert np.array_equal(alt[:,0],on[:,0]) and np.array_equal(altp[:,0],prob[:,0])
        trunc,_,trp=online(x,y,dev[:37]);assert np.array_equal(trunc,on[:,:37]) and np.array_equal(trp,prob[:,:37])
        ch=[]
        for eta in policy:
            ydev=y[dev];p,w=mix(prob,ydev,eta)
            for k0 in (37,91,181,365,731):
                pp,ww=mix(prob[:,:k0],ydev[:k0],eta);assert np.array_equal(pp,p[:k0]) and np.array_equal(ww,w[:k0])
                yy=ydev[:k0].copy();yy[-1]=1-yy[-1];pp,ww=mix(prob[:,:k0],yy,eta);assert pp[-1]==p[k0-1] and np.array_equal(ww[-1],w[k0-1])
            ch.append((p,w))
        for j,(lo,hi) in enumerate([(2019,2020),(2020,2022)]):
            te=(T>=stamp(lo))&(T<stamp(hi));y2=y[te];n=len(y2);sel=te[dev]
            rng=np.random.default_rng(20261229+g*2+j);bi=((rng.integers(0,n,size=(1000,math.ceil(n/30)))[:,:,None]+np.arange(30))%n).reshape(1000,-1)[:,:n]
            qy=y2[bi];n0=(qy==0).sum(axis=1);n1=(qy==1).sum(axis=1);assert min(n0)>0 and min(n1)>0
            def bd(v):
                w=v[bi];bt=.5*((w*(qy==0)).sum(axis=1)/n0+(w*(qy==1)).sum(axis=1)/n1);return float(np.sort(bt)[50])
            def cmp(v,b):
                diff=v-b;return dict(delta=float(BA(diff,y2)),lower=bd(diff),R=int((diff==1).sum()),D=int((diff==-1).sum()),byClass=[dict(R=int(((diff==1)&(y2==a)).sum()),D=int(((diff==-1)&(y2==a)).sum())) for a in range(2)])
            Q0=[(p[te]==y2).astype(int) for p in fixed];Q1=[(p[te]==y2).astype(int) for p in ext];Q2=[(p[sel]==y2).astype(int) for p in on]
            results=[]
            for g2,(Q,tag) in enumerate([(Q0,"FIXED"),(Q1,"EXTENDED"),(Q2,"ONLINE")]):
                for k,idx in enumerate(jj):
                    z=Q[k];r=dict(name=NAMES[idx]+"-"+tag,ba=float(BA(z,y2)),absoluteLower=bd(z),vsFixed=cmp(z,Q0[k]),vsExtended=cmp(z,Q1[k]),vsSameLAST=cmp(z,Q[0]),vsSameCOUNT=cmp(z,Q[1]),vsFixedLAST=cmp(z,Q0[0]),vsFixedCOUNT=cmp(z,Q0[1]))
                    if tag=="ONLINE":r.update(support=int(sp[k,sel].sum()),updates=len(y2))
                    results.append(r)
            def losses(p):
                return (p-y2)**2,-np.log(np.clip(np.where(y2==1,p,1-p),1e-12,1))
            for eta,(p,w) in zip(policy,ch):
                z=(p[sel]>.5).astype(int);ok=(z==y2).astype(int);s=w[sel];b,l=losses(p[sel]);ref=[]
                for k,idx in enumerate(jj):
                    br,lr=losses(prob[k,sel])
                    ref.append(dict(name=NAMES[idx],brier=float(BA(br,y2)),logloss=float(BA(lr,y2)),brierGain=float(BA(br-b,y2)),brierLower=bd(br-b),logGain=float(BA(lr-l,y2)),logLower=bd(lr-l)))
                results.append(dict(name=f"MIX-{eta}",ba=float(BA(ok,y2)),absoluteLower=bd(ok),vsOnlineLAST=cmp(ok,Q2[0]),vsOnlineCOUNT=cmp(ok,Q2[1]),vsExtendedLAST=cmp(ok,Q1[0]),vsExtendedCOUNT=cmp(ok,Q1[1]),meanWeights=s.mean(axis=0).tolist(),differentDecisions=int((z!=on[0,sel]).sum()),brier=float(BA(b,y2)),logloss=float(BA(l,y2)),lossComparisons=ref))
            output.append(dict(asset=asset,lo=lo,hi=hi,n=n,results=results))
    return dict(train=int(tr.sum()),extended=int(extended.sum()),prefix=pre,fixtures=fixture(),hashes=HASHES,trim=trim,windows=output,npVersion=np.__version__,python=sys.version.split()[0])
if __name__=="__main__":print(json.dumps(run(sys.argv[1:]),sort_keys=True,indent=2))

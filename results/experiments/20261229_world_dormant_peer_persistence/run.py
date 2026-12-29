"""Relative gap to peers and their dispersion; causal closed-day data."""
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


def fit(x,y,k):
    f=np.stack([np.bincount(x[y==a],minlength=k)+4/k for a in range(2)]);f/=f.sum(axis=1,keepdims=True)
    return f[1]/(f[0]+f[1])









def BA(v,y):return .5*(v[...,y==0].mean(axis=-1)+v[...,y==1].mean(axis=-1))

NAMES=["LAST","PEER-SIGN","ALL-RAW","LAST-RAW","EXACT-RAW","ALL-WEIGHTED","LAST-WEIGHTED","EXACT-WEIGHTED","LAG-WEIGHTED","ALL-ONLINE-BAL","LAST-ONLINE-BAL","EXACT-ONLINE-BAL","EXACT-FROZEN-CAL-BAL","LAG-ONLINE-BAL","EXACT-DELAY1","EXACT-DELAY7","EXACT-DELAY30","EXACT-CAL-EARLY","EXACT-CAL-LATE","EXACT-CLASS-DELAY7"]
NAMES += ["VETO-DELAY1","VETO-DELAY7","VETO-DELAY30","VETO-CLASS7","INTERSECTION","MAJORITY","UNION","LAG-DISAGREE-VETO"]
def features(d,i,g):
    ps=[h for h in range(4) if h!=g]
    last=int(d[g,i,0]>d[g,i-1,0])
    count=sum(d[h,i,0]>d[h,i-1,0] for h in ps)
    lag=sum(d[h,i-7,0]>d[h,i-8,0] for h in ps)
    return last,count,lag

def route(base,donor,context,y,initial,update=True,weights=(1,1)):
    # All labels in initial CAL are resolved before first TEST origin.
    # After forecasting index i, update using its resolved target, for i+1 only.
    hist={};res=[];supported=0;flips=0
    def add(i):
        if base[i]==donor[i]:return
        k=int(context[i]);n,r,m=hist.get(k,(0,0,0));w=weights[int(y[i])];hist[k]=(n+1,r+w*int(donor[i]==y[i]),m+w)
    for i in initial:add(i)
    for i in range(initial[-1]+1,len(y)):
        n,r,m=hist.get(int(context[i]),(0,0,0));disagree=base[i]!=donor[i]
        active=disagree and n>=12
        if active:supported+=1
        switch=active and 2*r>m
        res.append(int(donor[i] if switch else base[i]));flips+=switch
        if update:add(i)
    return np.array(res),supported,flips

def adaptive(base,donor,context,y,initial,prior,update=True,lag=False):
    # Counts of all resolved target labels including agreement, starting with frozen TRAIN.
    nclass=np.array(prior,dtype=int);hist={};res=[];supported=0;flips=0
    def add(i):
        nclass[int(y[i])]+=1
        if base[i]==donor[i]:return
        k=int(context[i]);n,r=hist.setdefault(k,(np.zeros(2,dtype=int),np.zeros(2,dtype=int)))
        n[int(y[i])]+=1;r[int(y[i])]+=int(donor[i]==y[i])
    for i in initial:add(i)
    for i in range(initial[-1]+1,len(y)):
        n,r=hist.get(int(context[i]),(np.zeros(2,dtype=int),np.zeros(2,dtype=int)))
        active=base[i]!=donor[i] and n.sum()>=12
        if active:supported+=1
        # exact cross multiplication: r0/N0+r1/N1 > half of n0/N0+n1/N1.
        switch=active and 2*(int(r[0])*int(nclass[1])+int(r[1])*int(nclass[0]))>int(n[0])*int(nclass[1])+int(n[1])*int(nclass[0])
        res.append(int(donor[i] if switch else base[i]));flips+=switch
        if update:add(i)
    return np.array(res),supported,flips
def perturbed(base,donor,context,y,initial,prior,start,dh=0,dc=0):
    nclass=np.array(prior,dtype=int);hist={};res=[];supported=flips=0
    def addclass(i):nclass[int(y[i])]+=1
    def addhist(i):
        if base[i]==donor[i]:return
        n,r=hist.setdefault(int(context[i]),(np.zeros(2,dtype=int),np.zeros(2,dtype=int)))
        n[int(y[i])]+=1;r[int(y[i])]+=int(donor[i]==y[i])
    for i in initial:addclass(i);addhist(i)
    for i in range(start,len(y)):
        ih=i-dh-1;ic=i-dc-1
        if ih>=start:addhist(ih)
        if ic>=start:addclass(ic)
        n,r=hist.get(int(context[i]),(np.zeros(2,dtype=int),np.zeros(2,dtype=int)))
        active=base[i]!=donor[i] and n.sum()>=12
        if active:supported+=1
        switch=active and 2*(int(r[0])*int(nclass[1])+int(r[1])*int(nclass[0]))>int(n[0])*int(nclass[1])+int(n[1])*int(nclass[0])
        res.append(int(donor[i] if switch else base[i]));flips+=switch
    return np.array(res),supported,flips
def checks_perturbed():
    count=0
    for v in product(range(2),repeat=6):
        y=np.array([1]*7+[0]*5+list(v));b=np.zeros(len(y),dtype=int);p=1-b;c=b.copy();ini=np.arange(12)
        for dh,dc in [(0,0),(1,1),(7,7),(30,30),(0,7)]:
            q=perturbed(b,p,c,y,ini,(40,40),12,dh,dc)[0]
            if (dh,dc)==(0,0):assert np.array_equal(q,adaptive(b,p,c,y,ini,(40,40))[0])
            for j in range(len(v)):
                z=y.copy();z[12+j]=1-z[12+j]
                q2=perturbed(b,p,c,z,ini,(40,40),12,dh,dc)[0]
                assert np.array_equal(q2[:j+1+min(dh,dc)],q[:j+1+min(dh,dc)])
                count+=1
        for keep,omit in [(ini[:6],ini[6:]),(ini[6:],ini[:6])]:
            z=y.copy();z[omit]=1-z[omit]
            assert np.array_equal(perturbed(b,p,c,y,keep,(40,40),12)[0],perturbed(b,p,c,z,keep,(40,40),12)[0]);count+=1
    return count
def check():
    fixtures=0
    for v in product(range(2),repeat=8):
        y=np.array([1]*7+[0]*5+list(v));b=np.zeros(20,dtype=int);p=1-b;c=np.zeros(20,dtype=int);ini=np.arange(12)
        r,_,_=adaptive(b,p,c,y,ini,(40,40))
        for j in range(8):
            z=y.copy();z[12+j]=1-z[12+j]
            v2,_,_=adaptive(b,p,c,z,ini,(40,40))
            assert np.array_equal(v2[:j+1],r[:j+1])
        fixtures+=1
    # Unequal exposure reverses a naive majority, no threshold tuned.
    y=np.array([1]*7+[0]*5+[1]);b=np.zeros(13,dtype=int);p=1-b;cc=b.copy();ini=np.arange(12)
    assert route(b,p,cc,y,ini)[0][0]==1 and adaptive(b,p,cc,y,ini,(1,100))[0][0]==0
    return fixtures+1

def fuse(pred):
    base=pred[0];nom=pred[11];delays=pred[[14,15,16,19]];mask=nom!=base;votes=(delays!=base).sum(axis=0)
    # Binary predictions: if a donor flips the base it necessarily agrees with any other flip.
    agree=delays==nom
    assert np.array_equal(agree[:,mask],(delays[:,mask]!=base[mask]))
    disagreement=np.any(delays!=nom,axis=0)
    prior=np.r_[False,disagreement[:-1]]
    return np.stack([np.where(mask&agree[k],nom,base) for k in range(4)]+[np.where(mask&np.all(agree,axis=0),nom,base),np.where(mask&(votes>=2),nom,base),np.where(mask|np.any(delays!=base,axis=0),1-base,base),np.where(mask&~prior,nom,base)])
def veto_diag(pred,y):
    base=pred[0];nom=pred[11];mask=nom!=base;good=mask&(nom==y);bad=mask&(nom!=y)
    n0=int((y==0).sum());n1=int((y==1).sum());w=np.where(y==0,.5/n0,.5/n1)
    ba0=float(BA(nom==y,y));g=np.sort(w[bad])[::-1];best=ba0+float(g.sum());k=0
    if ba0<.6:
        while k<len(g) and ba0+float(g[:k].sum())<.6-1e-12:k+=1
        minv=k if ba0+float(g[:k].sum())>=.6-1e-12 else None
    else:minv=0
    return dict(n0=n0,n1=n1,nomRepairs=int(good.sum()),nomHarms=int(bad.sum()),perfectVetoCeiling=best,minPerfectVeto60=minv,delayDif=[int((pred[j]!=nom).sum()) for j in (14,15,16,19)],vetoRemovedRepair=[int((good&(pred[j]==base)).sum()) for j in range(20,len(pred))],vetoRemovedHarm=[int((bad&(pred[j]==base)).sum()) for j in range(20,len(pred))])
def check_fuse():
    n=0
    for v in product(range(2),repeat=10):
        p=np.zeros((20,2),dtype=int);p[0]=[0,1];p[11]=v[:2]
        for j,g in enumerate((14,15,16,19)):p[g]=v[2+2*j:4+2*j]
        q=fuse(p)
        for j in range(4):assert np.array_equal(q[j]!=p[0],(p[11]!=p[0])&(p[(14,15,16,19)[j]]!=p[0]))
        assert np.all((q[4]!=p[0])<=(q[5]!=p[0])) and np.all((q[5]!=p[0])<=(q[6]!=p[0]))
        v2=p.copy();v2[:,1]=1-v2[:,1];assert np.array_equal(fuse(v2)[:,:1],q[:,:1])
        n+=1
    return n
SHADOW_NAMES=["SHADOW-LAST","SHADOW-TWO","SHADOW-CONTEXT","SHADOW-CONTEXT-TWO","SHADOW-DELAY7","SHADOW-CONTEXT-DELAY7","SHADOW-GOOD-CONTROL"]
NAMES+=SHADOW_NAMES
def shadow(base,nom,ctx,y,lag=0,local=False,depth=1,good=False):
    # Evaluate the frozen nominal decision in shadow even when vetoed.
    # Prior outcomes become eligible only after their target resolves.
    hist={};res=base.copy()
    for i in range(len(y)):
        j=i-lag-1
        if j>=0 and nom[j]!=base[j]:
            k=int(ctx[j]) if local else 0
            h=hist.setdefault(k,[]);h.append(int(nom[j]==y[j]))
        key=int(ctx[i]) if local else 0;h=hist.get(key,[])
        veto=len(h)>=depth and all(v==int(good) for v in h[-depth:])
        if nom[i]!=base[i] and not veto:res[i]=nom[i]
    return res
def shadows(base,nom,ctx,y):
    return np.stack([shadow(base,nom,ctx,y),shadow(base,nom,ctx,y,depth=2),shadow(base,nom,ctx,y,local=True),shadow(base,nom,ctx,y,local=True,depth=2),shadow(base,nom,ctx,y,lag=7),shadow(base,nom,ctx,y,lag=7,local=True),shadow(base,nom,ctx,y,good=True)])
def check_shadow():
    n=0
    for v in product(range(2),repeat=6):
        base=np.zeros(6,dtype=int);nom=np.ones(6,dtype=int);ctx=np.arange(6)%2;y=np.array(v);a=shadows(base,nom,ctx,y)
        assert np.all((a!=base)<=(nom!=base))
        assert np.all(a[:,0]==nom[0])
        for j in range(len(y)):
            y2=y.copy();y2[j]=1-y2[j];assert np.array_equal(a[:,:j+1],shadows(base,nom,ctx,y2)[:,:j+1]);n+=1
        assert np.array_equal(a[4],nom) and np.array_equal(a[5],nom)
    # When no nominal disagreement previously, there is no shadow event, even if base was wrong.
    b=np.array([0,0,0]);p=np.array([0,1,1]);y=np.array([1,0,1]);c=np.zeros(3,dtype=int)
    assert np.array_equal(shadow(b,p,c,y),[0,1,0])
    return n+1

DORM_NAMES=["DORM-ALL","DORM-RANK","DORM-SHAPE","DORM-JOINT","DORM-RANK-LAG7","DORM-SHAPE-LAG7","DORM-JOINT-DELAY7","DORM-INVERT"]
NAMES+=DORM_NAMES
PERSIST_NAMES=['PERSIST-PEER-MAJ','PERSIST-PEER-IDENT','PERSIST-OWN-DIVERGE','PERSIST-JOINT','PERSIST-MAJ-LAG7','PERSIST-IDENT-LAG7','PERSIST-JOINT-DELAY7','PERSIST-INVERT']
NAMES+=PERSIST_NAMES
def candle_context(d,i,g):
    # Closed candle, exact fraction. Relative high-low span vs three peer spans.
    v=[(d[h,i,1]-d[h,i,2])/d[h,i-1,0] for h in range(4)]
    rank=int(sum(v[g]>v[h] for h in range(4) if h!=g)>=2)
    shape=int(2*d[g,i,0]>d[g,i,1]+d[g,i,2])
    return rank,shape
def persist_context(d,i,g):
    ps=[h for h in range(4) if h!=g]
    q=[[int(d[h,j,0]>d[h,j-1,0]) for h in ps] for j in (i-2,i-1,i)]
    own=[int(d[g,j,0]>d[g,j-1,0]) for j in (i-2,i-1,i)]
    return persist_bits(q,own)
def persist_bits(q,own):
    maj=[int(sum(v)>=2) for v in q]
    return int(maj[0]==maj[1]==maj[2]),int(q[-1]==q[-2]),int(own[-1]!=maj[-1] and own[-2]!=maj[-2])
def check_persist_context():
    n=0
    for v in product(range(2),repeat=12):
        q=[list(v[3*j:3*j+3]) for j in range(3)];own=list(v[9:])
        z=persist_bits(q,own);assert all(x in (0,1) for x in z)
        assert z==persist_bits([[1-x for x in w] for w in q],[1-x for x in own])
        assert z==persist_bits([w[::-1] for w in q],own)
        assert z[1]<=int(sum(q[-1])==sum(q[-2]))
        n+=1
    return n
def dormant(b,p,nom,ctx,y,prior,half,start,delay=0,invert=False):
    # nom is the causal shadow replay starting after initial half-CAL; no attempt to predict before then.
    assert len(b)==len(p)==len(y)==len(ctx)==len(nom)
    cls=np.array(prior,dtype=int)+np.bincount(y[:half],minlength=2)
    hist={};res=[];nadded=0
    for i in range(half,len(y)):
        # Counts of all resolved labels, with at least one-day lag; omitted delayed labels only in witness.
        j=i-delay-1
        if j>=half:
            cls[int(y[j])]+=1
            if nom[j]==b[j] and p[j]!=b[j]:
                n,r=hist.setdefault(int(ctx[j]),(np.zeros(2,dtype=int),np.zeros(2,dtype=int)));n[int(y[j])]+=1;r[int(y[j])]+=int(p[j]==y[j])
        n,r=hist.get(int(ctx[i]),(np.zeros(2,dtype=int),np.zeros(2,dtype=int)))
        # Require at least 12 earlier inactive disagreements and class-balancing before any extra flip.
        score=2*(int(r[0])*int(cls[1])+int(r[1])*int(cls[0]))-(int(n[0])*int(cls[1])+int(n[1])*int(cls[0]))
        extra=nom[i]==b[i] and p[i]!=b[i] and n.sum()>=12 and (score<0 if invert else score>0)
        if i>=start:
            res.append(int(p[i] if extra else nom[i]));nadded+=extra
    return np.array(res),nadded
def check_dorm():
    n=0
    for v in product(range(2),repeat=6):
        b=np.zeros(20,dtype=int);p=1-b;nom=b.copy();nom[::3]=p[::3];ctx=np.arange(len(b))%2;y=np.array([1]*9+[0]*5+list(v))
        for lag,inv in [(0,False),(7,False),(0,True)]:
            q,_=dormant(b,p,nom,ctx,y,(30,30),0,14,lag,inv);assert np.all((nom[14:]!=b[14:])<=(q!=b[14:]))
            assert np.all((q!=nom[14:])<=((nom[14:]==b[14:])&(p[14:]!=b[14:])))
            for j in range(len(v)):
                z=y.copy();z[14+j]=1-z[14+j]
                assert np.array_equal(q[:j+1],dormant(b,p,nom,ctx,z,(30,30),0,14,lag,inv)[0][:j+1]);n+=1
    # Positive dormant support is indispensable; positive nominal outcomes never seed it.
    b=np.zeros(20,dtype=int);p=1-b;nom=p.copy();nom[-1]=0;y=np.ones(20,dtype=int);ctx=b.copy()
    assert dormant(b,p,nom,ctx,y,(20,20),0,19)[0][0]==0
    return n+1
def dormant_diag(pred,y,p):
    base=pred[0];nom=pred[11];inactive=(nom==base)&(p!=base);good=inactive&(p==y);bad=inactive&(p!=y);nom_bad=(nom!=base)&(nom!=y)
    n0=int((y==0).sum());n1=int((y==1).sum());w=np.where(y==0,.5/n0,.5/n1);ba=float(BA(nom==y,y))
    return dict(inactive=int(inactive.sum()),repairs=int(good.sum()),harms=int(bad.sum()),ceilingAddOnly=ba+float(w[good].sum()),ceilingAddAndVeto=ba+float(w[good|nom_bad].sum()),extraRepairs=[int((good&(q!=nom)).sum()) for q in pred[-16:]],extraHarms=[int((bad&(q!=nom)).sum()) for q in pred[-16:]])

def run(roots):
    ts,d,trim=read(roots);stamp=lambda y,m=1:int(dt.datetime(y,m,1,tzinfo=dt.timezone.utc).timestamp())
    ix=np.arange(32,len(ts)-1);T=ts[ix+1];tr=T<stamp(2018,7);cal=(T>=stamp(2018,7))&(T<stamp(2019))
    Y=(d[:,ix+1,0]>d[:,ix,0]).astype(int);prefix=0
    K=[]
    for g in range(4):
        K.append([features(d,i,g) for i in ix])
        for i in ix:
            if i%31==0:assert features(d,i,g)==features(d[:,:i+1],i,g);prefix+=1
    K=np.array(K);fixtures=check()+checks_perturbed()+check_fuse()+check_shadow()+check_dorm()+check_persist_context();out=[]
    for g,asset in enumerate(["BTC","ETH","XRP","LTC"]):
        k=K[g];y=Y[g];base=(fit(k[tr,0],y[tr],2)[k[:,0]]>.5).astype(int);donor=(fit(k[tr,1],y[tr],4)[k[:,1]]>.5).astype(int)
        # lagged donor uses identical frozen model and replaces only its temporal input
        lag=(fit(k[tr,1],y[tr],4)[k[:,2]]>.5).astype(int)
        mask=T>=stamp(2018,7);b=base[mask];p=donor[mask];l=lag[mask];yy=y[mask];z=k[mask];nc=int(cal.sum());ini=np.arange(nc)
        w=tuple(int((y[tr]==1-a).sum()) for a in range(2));assert min(w)>0
        contexts=[np.zeros(len(yy),dtype=int),z[:,0],4*z[:,0]+z[:,1]]
        prior=tuple(int((y[tr]==a).sum()) for a in range(2));rr=[route(b,p,cc,yy,ini) for cc in contexts]+[route(b,p,cc,yy,ini,weights=w) for cc in contexts]+[route(b,l,4*z[:,0]+z[:,2],yy,ini,weights=w)]+[adaptive(b,p,cc,yy,ini,prior) for cc in contexts]+[adaptive(b,p,contexts[2],yy,ini,prior,update=False),adaptive(b,l,4*z[:,0]+z[:,2],yy,ini,prior)]
        nom=perturbed(b,p,contexts[2],yy,ini,prior,nc);assert np.array_equal(nom[0],rr[9][0])
        rr += [perturbed(b,p,contexts[2],yy,ini,prior,nc,h,h) for h in (1,7,30)]
        rr += [perturbed(b,p,contexts[2],yy,k0,prior,nc) for k0 in (ini[:nc//2],ini[nc//2:])]
        rr += [perturbed(b,p,contexts[2],yy,ini,prior,nc,0,7)]
        pred=np.stack([b[nc:],p[nc:]]+[r[0] for r in rr]);pred=np.concatenate([pred,fuse(pred)],axis=0);testT=T[T>=stamp(2019)];testY=yy[nc:];pred=np.concatenate([pred,shadows(pred[0],pred[11],contexts[2][nc:],testY)],axis=0)
        # First half CAL fits initial nominal shadow; second half supplies out-of-sample dormant outcomes.
        half=nc//2
        ns=perturbed(b,p,contexts[2],yy,ini[:half],prior,half)[0]
        assert np.array_equal(ns[nc-half:],pred[11])
        nfull=np.r_[b[:half],ns]
        f=np.array([candle_context(d,i,g) for i in ix]);f=f[mask]
        for i in ix[::31]:
            assert candle_context(d,i,g)==candle_context(d[:,:i+1],i,g);prefix+=1
        rank,shape=f.T;oldrank=np.r_[np.zeros(7,dtype=int),rank[:-7]];oldshape=np.r_[np.zeros(7,dtype=int),shape[:-7]]
        ctxs=[np.zeros(len(b),dtype=int),rank,shape,rank*2+shape,oldrank,oldshape,rank*2+shape,rank*2+shape]
        new=np.stack([dormant(b,p,nfull,cc,yy,prior,half,nc,7 if k==6 else 0,k==7)[0] for k,cc in enumerate(ctxs)])
        assert np.all((pred[11]!=pred[0])<=(new!=pred[0]))
        assert np.all((new!=pred[11])<=((pred[11]==pred[0])&(pred[1]!=pred[0])))
        pred=np.concatenate([pred,new],axis=0)
        f2=np.array([persist_context(d,i,g) for i in ix])[mask]
        for i in ix[::31]:
            assert persist_context(d,i,g)==persist_context(d[:,:i+1],i,g);prefix+=1
        maj,ident,div=f2.T;oldmaj=np.r_[np.zeros(7,dtype=int),maj[:-7]];oldident=np.r_[np.zeros(7,dtype=int),ident[:-7]]
        joint=4*maj+2*ident+div
        ctx2=[maj,ident,div,joint,oldmaj,oldident,joint,joint]
        add2=np.stack([dormant(b,p,nfull,cc,yy,prior,half,nc,7 if k==6 else 0,k==7)[0] for k,cc in enumerate(ctx2)])
        assert np.all((pred[11]!=pred[0])<=(add2!=pred[0]))
        assert np.all((add2!=pred[11])<=((pred[11]==pred[0])&(pred[1]!=pred[0])))
        pred=np.concatenate([pred,add2],axis=0)
        for j,(lo,hi) in enumerate([(2019,2020),(2020,2022)]):
            te=(testT>=stamp(lo))&(testT<stamp(hi));y2=testY[te];n=len(y2);ok=(pred[:,te]==y2).astype(int)
            rng=np.random.default_rng(20261229+g*2+j);bi=((rng.integers(0,n,size=(1000,math.ceil(n/30)))[:,:,None]+np.arange(30))%n).reshape(1000,-1)[:,:n]
            def cmp(a,b):
                diff=ok[a]-ok[b];qy=y2[bi];v=diff[bi];n0=(qy==0).sum(axis=1);n1=(qy==1).sum(axis=1);good=(n0>0)&(n1>0);ba=.5*((v*(qy==0)).sum(axis=1)[good]/n0[good]+(v*(qy==1)).sum(axis=1)[good]/n1[good]);return dict(delta=float(BA(diff,y2)),lower=float(np.sort(ba)[int(.05*len(ba))]),repairs=int((diff==1).sum()),harms=int((diff==-1).sum()),flips=int((pred[a,te]!=pred[b,te]).sum()))
            res=[dict(name=name,ba=float(BA(ok[i],y2)),vsLAST=cmp(i,0),vsPEER=cmp(i,1),vsALL=cmp(i,2),vsRAW=cmp(i,4),vsLAG=cmp(i,13),vsFIXED=cmp(i,7),vsONLINE=cmp(i,11),vsDELAY7=cmp(i,15)) for i,name in enumerate(NAMES)]
            dis=pred[0,te]!=pred[1,te]
            out.append(dict(asset=asset,lo=lo,hi=hi,n=n,train=int(tr.sum()),cal=nc,disagreements=int(dis.sum()),trainClassWeights=list(w),results=res,switched=[int((q[te]!=pred[0,te]).sum()) for q in pred],oracle=float(BA(ok[:2].any(axis=0),y2)),veto=veto_diag(pred[:,te],y2),dormant=dormant_diag(pred[:,te],y2,p[nc:][te])))
    return dict(prefix=prefix,fixtures=fixtures,hashes=HASHES,trim=trim,windows=out)
if __name__=="__main__":print(json.dumps(run(sys.argv[1:]),sort_keys=True,indent=2))

"""H1 interval-length ablation, same causal threshold support."""
import os
os.environ["OPENBLAS_NUM_THREADS"]="1"
os.environ["OMP_NUM_THREADS"]="1"
os.environ["MKL_NUM_THREADS"]="1"
import numpy as np
import datetime as dt, calendar, hashlib, json, math, sys
from pathlib import Path
HASHES={
"2018-01":"007da2f49530adc43801bb53ea8965a80b2ec1e8cd6bd140a719bc86e8233d31",
"2018-02":"ebbca787208c4243d878d4e07c41ac4556ea3e5f58fa42bfc12672482a2e27be",
"2018-03":"74b794d2f2221925d3f62094b67de75989acd02a9094a027d7e69e253e35de0d",
"2018-04":"4922175b5b1702a71f4a15753ffe638d163f737c5878f7a9d2fe8923112d28d4",
"2018-05":"f8cd754629a336a713d871d752b9cd574d7871d8991c61d2ae4d73a7c205b5b9",
"2018-06":"cbbfcf080e1476ee9d88694774363b3b4ef428dec42e31102ca64ea3c5b4c31a",
"2018-07":"04a693658b7e06e172afebf06f31444c853688a0dd93193a05913c52f40d50fe",
"2018-08":"44512d29913715dbe653215516c27f162e7417f81450d0a96f3a47eeb6ff091b",
"2018-09":"262158769c85b18d66631cd40c3226fcedb4cdf5e1033b967f79f3d542d4da77",
"2018-10":"afe267689c5e5fe8dc683054a181439ffa6fb6730b26336bd9a3d48b5ed8d025",
"2018-11":"26956a649a77f091cf508f07c6c2640f3c640b78bf9730ae4aabef67a2d941da",
"2018-12":"a0cf4660c1a27fb54e7418bc72b32dcf226f91fee1b20d4af1e128a01bddfc15",
"2019-08":"221616f07d96e6a377e2e45422ede816bef930b075652a043e9f7523b99fb121",
"2019-09":"5d8dd5bac7ca82534f7de3f4303922843397bb3f8db2d7882eaed4d381f6cd2d",
"2019-11":"5fe3f9dbb257dd5e33e3a9a0f1f8c162dea3fd08bb4dad882d5bfb78e53997fd",
"2019-12":"ff3a4e886c00c7b72d98a1ff74a7656996a416a27ceb50e6e33fc882a3e84d79"}
def read(roots):
    rows={}
    for m,h in HASHES.items():
        y,mo=map(int,m.split("-"));root=roots[3 if y==2019 else 0 if mo<=6 else 1 if mo<=9 else 2]
        raw=(Path(root)/(m+".json")).read_bytes();assert hashlib.sha256(raw).hexdigest()==h,m
        data=json.loads(raw)["data"];assert data["pair"]=="BTC/USD"
        a=data["ohlc"];start=int(dt.datetime(y,mo,1,tzinfo=dt.timezone.utc).timestamp());n=calendar.monthrange(y,mo)[1]*24
        assert len(a)==n
        for i,z in enumerate(a):
            t=int(z["timestamp"]);assert t==start+i*3600 and t not in rows
            o,hi,lo,c,v=[float(z[k]) for k in ("open","high","low","close","volume")];assert all(map(math.isfinite,(o,hi,lo,c,v))) and 0<lo<=min(o,c)<=max(o,c)<=hi and v>=0
            from decimal import Decimal
            vals=[Decimal(str(z[k]))*100_000_000 for k in ("open","high","low","close")]
            assert all(v==v.to_integral_value() for v in vals)
            rows[t]=(int(vals[3]),int(vals[1]),int(vals[2]),int(vals[0]),Decimal(str(z['volume'])))
    return rows

















from itertools import product
NAMES=["LAST","COUNT"]+[f"{s}-{m}" for s in ("REAL","ROT") for m in ("RAW","END","ALL","SHARED-NOM","SHARED-ALL","RAW-LENGTH-VOTE","LENGTH-NOM","LENGTH-VOTE","LENGTH-ALL")]
def code(w,last):
    ix=[i for i,v in enumerate(w) if v]
    t=ix[-1] if ix else -1
    a=8 if t<0 else 7-t
    age=4 if a==8 else 0 if a==0 else 1 if a<=2 else 2 if a<=4 else 3
    return 20*last+5*(w[t] if t>=0 else 0)+age
def possible(dist,twice,last,rotation=False):
    # twice=2d, exact integer distances times 20; midpoints use doubled grid.
    lo,hi,nom=9*twice,11*twice,10*twice
    scaled=[(20*l,20*h) for l,h in dist]
    cut=sorted(set([lo,hi]+[v for pair in scaled for v in pair if lo<=v<=hi]))
    def at(t2):
        w=[int(2*l>=t2)+2*int(2*h>=t2) for l,h in scaled]
        if rotation:w=w[1:]+w[:1]
        return code(w,last)
    k=[2*v for v in cut]+[a+b for a,b in zip(cut,cut[1:])]
    full=tuple(sorted(set(map(at,k))));ends=tuple(sorted({at(2*lo),at(2*nom),at(2*hi)}));n=at(2*nom)
    assert set(ends)<=set(full) and n in full
    mass=[0]*40
    for a,b in zip(cut,cut[1:]):mass[at(a+b)]+=b-a
    assert sum(mass)==hi-lo and all(not v or j in full for j,v in enumerate(mass))
    return n,full,ends,tuple(mass)
def feature(z,i):
    a=[int(z[k][0]>z[k-1][0]) for k in range(i-7,i+1)];last=a[-1];j=i-8;mid=z[j][0]
    rs=sorted(v[1]-v[2] for v in z[j-15:j+1]);twice=max(2,rs[7]+rs[8])
    dist=[(mid-v[2],v[1]-mid) for v in z[j+1:i+1]]
    return last,9*last+sum(a),possible(dist,twice,last),possible(dist,twice,last,True)
def check():
    n=0
    for v in product(range(9,12),repeat=8):
        z=[(v[j],v[j+1]) for j in range(0,8,2)]*2
        nom,full,ends,mass=possible(z,20,1)
        for t in (9,10,11):assert code([int(l>=t)+2*int(h>=t) for l,h in z],1) in full
        n+=1
    z=[(98,0),(0,96),(0,0),(92,0)]+[(0,0)]*4
    _,a,b,_=possible(z,200,0);assert set(a)-set(b)
    _,a,_,mass=possible([(9,0)]+[(0,0)]*7,20,0);assert len(a)==2 and sum(bool(v) for v in mass)==1
    assert vote((1,1),np.array([False,True]),False)==False and vote((1,1),np.array([False,True]),True)==True
    return n+3
def vote(mass,tab,base):
    a=sum(v for v,t in zip(mass,tab) if t);total=sum(mass)
    return base if a*2==total else a*2>total
def fit(z,y,idx,k,mode):
    c=np.zeros((2,k));n=np.bincount(y,minlength=2)
    for row,q in zip(z,y):
        val=row[idx];ks=(val,) if idx<2 else (val[0],) if mode=="nom" else val[1]
        if mode=="mass":
            c[q]+=np.array(val[3])/sum(val[3])
        else:
            for s in ks:c[q,s]+=1/len(ks)
    assert np.allclose(c.sum(axis=1),n)
    f=c+4/k;f/=f.sum(axis=1)[:,None]
    return f[1]>f[0]
def ba(v,y):return .5*(v[...,y==0].mean(axis=-1)+v[...,y==1].mean(axis=-1))
def run(roots):
    rows=read(roots);ts=sorted(rows);stamp=lambda a,b:int(dt.datetime(a,b,1,tzinfo=dt.timezone.utc).timestamp())
    segments=[];seg=[]
    for t in ts:
        if seg and t-seg[-1]!=3600:segments.append(seg);seg=[]
        seg.append(t)
    if seg:segments.append(seg)
    bases=[];prefix=0
    for seg in segments:
        z=[rows[t] for t in seg]
        for i in range(128,len(seg)-1):
            v=feature(z,i)
            if i%31==0:assert v==feature(z[:i+1],i);prefix+=1
            bases.append((seg[i+1],int(z[i+1][0]>z[i][0]),v))
    fixtures=check();T=np.array([v[0] for v in bases]);Y=np.array([v[1] for v in bases]);Z=[v[2] for v in bases]
    tr=T<stamp(2018,7);training=[Z[i] for i in np.flatnonzero(tr)]
    base=fit(training,Y[tr],0,2,"nom");cnt=fit(training,Y[tr],1,18,"nom")
    models=[(fit(training,Y[tr],j,40,"nom"),fit(training,Y[tr],j,40,"full"),fit(training,Y[tr],j,40,"mass")) for j in (2,3)];out=[]
    for k,(lo,hi) in enumerate([(stamp(2019,8),stamp(2019,10)),(stamp(2019,11),stamp(2020,1))]):
        te=(T>=lo)&(T<hi);y=Y[te];test=[Z[i] for i in np.flatnonzero(te)];n=len(y)
        last=np.array([base[z[0]] for z in test]);pred=[last,np.array([cnt[z[1]] for z in test])];diag={}
        for j,(m,u,l) in enumerate(models,2):
            a=[v[j] for v in test];raw=np.array([m[nom] for nom,_,_,_ in a]);pred.append(raw)
            for mode in ("END","ALL","SHARED-NOM","SHARED-ALL"):
                tab=u if mode.startswith("SHARED") else m
                p=[]
                for i,(nom,full,ends,mass) in enumerate(a):
                    val=ends if mode=="END" else (nom,) if mode=="SHARED-NOM" else full
                    q=tab[list(val)];p.append(q[0] if np.all(q==q[0]) else last[i])
                pred.append(np.array(p))
            pred.extend([np.array([vote(v[3],m,last[i]) for i,v in enumerate(a)]),np.array([l[v[0]] for v in a]),np.array([vote(v[3],l,last[i]) for i,v in enumerate(a)]),np.array([l[v[1][0]] if np.all(l[list(v[1])]==l[v[1][0]]) else last[i] for i,v in enumerate(a)])])
            diag[str(j)]=dict(zeroMass=sum(len(full)>sum(bool(x) for x in mass) for _,full,_,mass in a),lengthFitChanges=sum(l[nom]!=u[nom] for nom,_,_,_ in a),multi=sum(len(full)>1 for _,full,_,_ in a),extraInterior=sum(len(full)>len(ends) for _,full,ends,_ in a),gateConflict=sum(all(m[x]==m[nom] for x in ends) and not all(m[x]==m[nom] for x in full) for nom,full,ends,_ in a),nominalFitChanges=sum(u[nom]!=m[nom] for nom,_,_,_ in a))
        d=np.stack(pred);ok=(d==y[None,:]).astype(int);rng=np.random.default_rng(20261229+k);ix=((rng.integers(0,n,(1000,math.ceil(n/24)))[:,:,None]+np.arange(24))%n).reshape(1000,-1)[:,:n]
        res=[]
        for j,name in enumerate(NAMES):
            def cmp(b):
                diff=ok[j]-ok[b];yy=y[ix];dd=diff[ix];cnt0=(yy==0).sum(axis=1);cnt1=(yy==1).sum(axis=1)
                vals=.5*((dd*(yy==0)).sum(axis=1)/cnt0+(dd*(yy==1)).sum(axis=1)/cnt1)
                return dict(delta=float(ba(diff,y)),lower=float(np.sort(vals)[int(.05*len(vals))]),repairs=int((diff==1).sum()),harms=int((diff==-1).sum()),flips=int((d[j]!=d[b]).sum()))
            res.append(dict(name=name,ba=float(ba(ok[j],y)),vsLAST=cmp(0),vsRAW=cmp(j if j<2 else 2 if j<11 else 11),vsROT=cmp(j if j<2 else 11+(j-2)%9),vsUNIFORM=cmp(j if j<2 else (2 if j<11 else 11)+4)))
        out.append(dict(window=['2019AugSep','2019NovDec'][k],n=n,diag=diag,results=res))
    return dict(prefix=prefix,fixtures=fixtures,hashes=HASHES,train=int(tr.sum()),windows=out)
if __name__=="__main__":print(json.dumps(run(sys.argv[1:]),sort_keys=True,indent=2,default=lambda x:x.item() if isinstance(x,np.generic) else x))

"""TRAME H1 alphabet transport. Arguments: four directories, frozen native 2018 Q1/2, Q3, Q4, 2019 months."""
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
            rows[t]=tuple(int(v) for v in vals)
    return rows




def sign(x):return int(x>0)-int(x<0)
def parse(v,mode,schedule=None):
    S=L=first=token=age=count=0;states=[];events=[]
    for i,x in enumerate(v):
        S+=x;L+=1
        if not first and S:first=sign(S)
        trig=L>=2 and first*sign(S)<0
        close=L==4 if mode=="fixed" else bool(schedule[i]) if mode=="schedule" else L==8 or trig
        if close:
            token=sign(S);events.append((i,L));S=L=first=0;age=0;count+=1
        else:age+=1
        states.append((token,age,count,int(close)))
    return states,events
def allm(w):
    g=[x[0] for x in w];b=[x[1] for x in w];G,ge=parse(g,"own");B,be=parse(b,"own");G4,_=parse(g,"fixed");B4,_=parse(b,"fixed");gb=[0]*len(w);bb=[0]*len(w)
    for i,n in ge:gb[i]=1
    for i,n in be:bb[i]=1
    BG,bge=parse(b,"schedule",gb);GB,gbe=parse(g,"schedule",bb);assert bge==ge and gbe==be
    return [G,B,G4,B4,BG,GB],(len(ge),len(be))
def run(roots):
    from itertools import product
    fixtures=checks=0
    for tup in product(tuple(product((-1,0,1),repeat=2)),repeat=4):
        a,_=allm(tup);b,_=allm([(-g,-h) for g,h in tup])
        for i in range(4):
            q,_=allm(tup[:i+1])
            for j in range(6):
                v,z=a[j][i],b[j][i];assert v==q[j][-1] and v[0]==-z[0] and v[1:]==z[1:];checks+=1
        fixtures+=6
    rows=read(roots);ts=np.array(sorted(rows));w=np.array([rows[t] for t in ts]);c=w[:,3];sg=np.r_[0,(np.diff(c)>0).astype(int)]
    edges=np.r_[0,np.flatnonzero(np.diff(ts)!=3600)+1,len(ts)]
    st=[np.zeros((len(ts),4),dtype=int) for _ in range(6)];pairs=[0,0]
    for b,q in zip(edges[:-1],edges[1:]):
        rs=[(int(w[i,0])-int(c[i-1]),int(c[i])-int(w[i,0])) for i in range(b+1,q)];assert all(g+h==int(c[i])-int(c[i-1]) for i,(g,h) in zip(range(b+1,q),rs));allstates,pc=allm(rs);pairs=[v+z for v,z in zip(pairs,pc)]
        for j in range(6):st[j][b+1:q]=allstates[j]
    valid=np.array([t for t in range(19,len(ts)-1) if ts[t+1]-ts[t-19]==20*3600]);tt=ts[valid+1];y=sg[valid+1];last=sg[valid]
    stamp=lambda y,m:int(dt.datetime(y,m,1,tzinfo=dt.timezone.utc).timestamp())
    tr=np.flatnonzero(tt<stamp(2019,1));assert np.all(np.diff(tt[tr])==3600)
    a,b,c0,d,e,f=[z[valid] for z in st];assert all(np.min(q[:,2])>0 for q in (a,b,c0,d,e,f))
    def join(a,b):return 36*last+4*(3*(a[:,0]+1)+b[:,0]+1)+2*a[:,3]+b[:,3]
    x=np.stack([last,3*last+a[:,0]+1,3*last+b[:,0]+1,join(a,b),join(c0,d),join(a,e),join(f,b),join(st[0][valid-1],st[1][valid-1]),3*last+np.sign(a[:,1]-b[:,1])+1,4*last+2*a[:,3]+b[:,3]],axis=1)
    names=["LAST","GAP-ONLY","BODY-ONLY","ASYNC","SYNC-FIX4","GAP-CLOCK","BODY-CLOCK","ASYNC-LAG","AGE-DIFF","FRESH"];sizes=[2,6,6,72,72,72,72,72,6,8]
    ps=[]
    for j,k in enumerate(sizes):
        f=np.stack([np.bincount(x[tr[y[tr]==cls],j],minlength=k)+4/k for cls in range(2)]);f/=f.sum(axis=1,keepdims=True)
        p=f[1]/f.sum(axis=0);ps.append(p[x[:,j]])
    ps=np.array(ps);ds=ps>.5;out=[]
    for j,(lo,hi,name) in enumerate([(stamp(2019,8),stamp(2019,10),"2019AugSep"),(stamp(2019,11),stamp(2020,1),"2019NovDec")]):
        sel=(tt>=lo)&(tt<hi);z=y[sel];dd=ds[:,sel];pp=ps[:,sel];t=tt[sel];k=len(t);assert np.all(np.diff(t)==3600)
        rng=np.random.default_rng(20261228+j);ix=((rng.integers(0,k,size=(1000,math.ceil(k/24)))[:,:,None]+np.arange(24))%k).reshape(1000,-1)[:,:k]
        def ba(a):return float((a[z==0].mean()+a[z==1].mean())/2)
        def cmp(a,b):
            diff=(a==z).astype(int)-(b==z).astype(int);yy=z[ix];v=diff[ix];nn0=(yy==0).sum(axis=1);nn1=(yy==1).sum(axis=1);ok=(nn0>0)&(nn1>0);bb=.5*((v*(yy==0)).sum(axis=1)[ok]/nn0[ok]+(v*(yy==1)).sum(axis=1)[ok]/nn1[ok])
            return dict(delta=ba(diff),raw_delta=float(diff.mean()),lower=float(np.sort(bb)[int(.05*len(bb))]),repairs=[int(((diff==1)&(z==c)).sum()) for c in (0,1)],harms=[int(((diff==-1)&(z==c)).sum()) for c in (0,1)],flips=int((a!=b).sum()))
        out.append(dict(name=name,n=k,classes=[int((z==a0).sum()) for a0 in (0,1)],emissions=[int(q[sel,3].sum()) for q in (a,b)],fresh=np.bincount(2*a[sel,3]+b[sel,3],minlength=4).tolist(),async_differences=[int((x[sel,3]!=x[sel,k]).sum()) for k in (4,5,6,7)],results=[dict(name=n,support=int(len(set(x[tr,i]))),ba=ba(dd[i]==z),raw=float((dd[i]==z).mean()),balanced_nll=ba(-np.log(np.where(z,pp[i],1-pp[i]))),vsLAST=cmp(dd[i],dd[0]),vsGAP=cmp(dd[i],dd[1]),vsBODY=cmp(dd[i],dd[2]),vsFIX4=cmp(dd[i],dd[4]),vsGAPCLOCK=cmp(dd[i],dd[5]),vsBODYCLOCK=cmp(dd[i],dd[6]),vsLAG=cmp(dd[i],dd[7])) for i,n in enumerate(names)]))
    return dict(fixtures=fixtures,checks=checks,matching_events=pairs,hashes=HASHES,train=int(len(tr)),windows=out)
if __name__=="__main__":print(json.dumps(run(sys.argv[1:]),sort_keys=True,indent=2))

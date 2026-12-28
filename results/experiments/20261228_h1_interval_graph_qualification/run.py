"""H1 splice robustness clock. Four pinned Bitstamp native directories."""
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





from itertools import product
def sign(x):return int(x>0)-int(x<0)
def content(w):
    p=sum(w);a=sum(sum(w[:i]) for i in range(1,len(w)+1));q=sorted(w);n=len(w);md=q[(n-1)//2] if n%2 else q[n//2-1]+q[n//2]
    return 9*(sign(p)+1)+3*(sign(md)+1)+sign(2*a-(n+1)*p)+1

def comps(w):
    if not w:return 0
    a=sorted(w,key=lambda v:(v[0],v[1]));n=1;end=a[0][1]
    for lo,hi,_ in a[1:]:
        if lo>end:n+=1;end=hi
        else:end=max(end,hi)
    return n
def overlap(a,b):return a[0]<=b[1] and b[0]<=a[1]
def brute(w):
    n=0;seen=set()
    for i in range(len(w)):
        if i in seen:continue
        n+=1;stack=[i];seen.add(i)
        while stack:
            j=stack.pop()
            for k in range(len(w)):
                if k not in seen and overlap(w[j],w[k]):seen.add(k);stack.append(k)
    return n
def parse(w,policy,clock=None):
    word=[];out=[];events=[];last=ln=0
    for i,x in enumerate(w):
        if policy=='CLOCK-LAG' and i==0:out.append((0,0));continue
        prev=comps(word);adj=bool(word) and overlap(word[-1],x);word.append(x);n=len(word);cur=comps(word)
        fire=n>=4 and (prev>=2 and cur==1 if policy==0 else cur<prev if policy==1 else adj if policy==2 else False)
        close=n==4 if policy=='FIX4' else bool(clock[i-1]) if policy=='CLOCK-LAG' else fire or n==8
        if close:
            assert 4<=n<=8
            last=content([x[2] for x in word]);ln=n;events.append(i);word=[]
        out.append((last,ln))
    return out,events
def allp(w):
    a=parse(w,0);clock=[0]*len(w)
    for i in a[1]:clock[i]=1
    r=[a,parse(w,1),parse(w,2),parse(w,'FIX4'),parse(w,'FIX8'),parse(w,'CLOCK-LAG',clock)]
    assert r[5][1]==[i+1 for i in a[1] if i+1<len(w)]
    return [x[0] for x in r],[x[1] for x in r]
def fixtures():
    alpha=[(l,h,h-l) for l in range(3) for h in range(l,3)];nf=checks=0;diffs=[0]*3
    for w in product(alpha,repeat=5):
        w=list(w);a,e=allp(w);_,mirror=allp([(-h,-l,-r) for l,h,r in w]);_,move=allp([(l+100,h+100,r) for l,h,r in w]);assert e==mirror==move
        for j in range(3):diffs[j]+=e[0]!=e[j+1]
        for t in range(1,6):
            p=w[:t];assert comps(p)==brute(p);z,_=allp(p);assert all(x[t-1]==y[-1] for x,y in zip(a,z));checks+=1
        nf+=1
    assert (nf,checks,diffs)==(7776,38880,[144,6002,7128])
    return nf,checks,diffs
def run(roots):
    nf,checks,diffs=fixtures();rows=read(roots);ts=np.array(sorted(rows));c=np.array([rows[t][3] for t in ts]);st=np.zeros((len(ts),6,2),dtype=int);edges=np.r_[0,np.flatnonzero(np.diff(ts)!=3600)+1,len(ts)]
    qual=[]
    for i,j in zip(edges[:-1],edges[1:]):
        r=[(rows[ts[t+1]][2],rows[ts[t+1]][1],int(c[t+1])-int(c[t])) for t in range(i,j-1)];z,e=allp(r);st[i+1:j]=np.array(z).transpose(1,0,2)
        early=[sum(v-(w[k-1] if k else -1)<8 for k,v in enumerate(w)) for w in e]
        qn=max(0,len(r)-19);diff=int((np.array(z[0])[19:]!=np.array(z[4])[19:]).any(axis=1).sum())
        qual.append(dict(segment=dt.datetime.fromtimestamp(int(ts[i]),dt.timezone.utc).isoformat(),hours=int(j-i),closures=[len(w) for w in e],early=early,code_diffs_FIX8=diff,common_codes=qn,reconnect_rate=early[0]/len(e[0]),code_diff_rate=diff/qn))
    qualified=all(q['reconnect_rate']>=.05 and q['code_diff_rate']>=.05 for q in qual)
    if not qualified:return dict(fixtures=nf,checks=checks,diffs=diffs,qual=qual,qualified=False,hashes=HASHES,windows=[])
    sg=np.r_[0,(np.diff(c)>0).astype(int)]
    ix=np.array([t for t in range(19,len(ts)-1) if ts[t+1]-ts[t-19]==20*3600]);tt=ts[ix+1];y=sg[ix+1];last=sg[ix]
    assert all((st[ix,:,1]>=4).flat) and all(st[ix-1,0,1]>=4)
    joint=lambda q:135*last+27*(q[:,1]-4)+q[:,0]
    X=[last,5*last+st[ix,0,1]-4]+[joint(st[ix,j]) for j in range(6)]+[joint(st[ix-1,0])]
    names=['LAST','AGE','RECONNECT','MERGE','OVERLAP','FIX4','FIX8','CLOCK-LAG','TOKEN-LAG'];sizes=[2,10]+[270]*7
    stamp=lambda a,b:int(dt.datetime(a,b,1,tzinfo=dt.timezone.utc).timestamp())
    tr=tt<stamp(2019,1);out=[]
    for k,(lo,hi) in enumerate([(stamp(2019,8),stamp(2019,10)),(stamp(2019,11),stamp(2020,1))]):
        te=(tt>=lo)&(tt<hi);z=y[te];n=len(z);p=[]
        for x,s in zip(X,sizes):
            f=np.array([np.bincount(x[tr&(y==q)],minlength=s)+4/s for q in (0,1)]);f/=f.sum(axis=1)[:,None]
            p.append(f[1,x[te]]/(f[0,x[te]]+f[1,x[te]]))
        d=np.array(p)>.5
        rng=np.random.default_rng(20261228+k);bi=((rng.integers(0,n,size=(1000,math.ceil(n/24)))[:,:,None]+np.arange(24))%n).reshape(1000,-1)[:,:n]
        def BA(v):return float((v[z==0].mean()+v[z==1].mean())/2)
        def cmp(a,b):
            v=(a==z).astype(int)-(b==z).astype(int);yy=z[bi];vv=v[bi];n0=(yy==0).sum(axis=1);n1=(yy==1).sum(axis=1);ok=(n0>0)&(n1>0);ba=.5*((vv*(yy==0)).sum(axis=1)[ok]/n0[ok]+(vv*(yy==1)).sum(axis=1)[ok]/n1[ok])
            return dict(delta=BA(v),lower=float(np.sort(ba)[int(.05*len(ba))]),repairs=int((v==1).sum()),harms=int((v==-1).sum()),flips=int((a!=b).sum()))
        out.append(dict(window=['2019AugSep','2019NovDec'][k],train=int(tr.sum()),n=n,classes=np.bincount(z,minlength=2).tolist(),route_vs=[int((X[2][te]!=X[j][te]).sum()) for j in range(3,9)],results=[dict(name=name,ba=BA(d[i]==z),raw=float((d[i]==z).mean()),vsLAST=cmp(d[i],d[0]),vsMERGE=cmp(d[i],d[3]),vsOVERLAP=cmp(d[i],d[4]),vsFIX8=cmp(d[i],d[6]),vsCLOCK=cmp(d[i],d[7])) for i,name in enumerate(names)]))
    return dict(fixtures=nf,checks=checks,diffs=diffs,qual=qual,qualified=True,hashes=HASHES,windows=out)
if __name__=='__main__':print(json.dumps(run(sys.argv[1:]),sort_keys=True,indent=2))

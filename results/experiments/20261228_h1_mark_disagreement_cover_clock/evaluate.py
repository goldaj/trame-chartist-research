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





from itertools import product
def sign(x):return int(x>0)-int(x<0)
def mark(a,b):
    o,h,l,c=a;on,hn,ln,cn=b;y=int(cn>c)
    return 4*int(y!=int(2*cn>h+l))+2*int(y!=int(hn+ln>2*c))+int(y!=int(hn+ln>h+l))
def parse(rr,mm,mode,schedule=None):
    n=p=mask=bits=unstable=lastlen=token=emissions=triggers=0;states=[];events=[]
    for i,(r,m) in enumerate(zip(rr,mm)):
        if mode=="delayed" and i==0:states.append((0,0,0,0,0));continue
        n+=1;p+=int(r);m=int(m);mask|=m;bits+=m.bit_count();unstable+=int(m!=0)
        trig=n>=2 and (bits>=3 if mode=="count" else mask==7)
        close=n==4 if mode=="fixed" else bool(schedule[i-1]) if mode=="delayed" else n==8 or trig
        if close:
            lastlen=n;token=2*(sign(p)+1)+int(2*unstable>n);emissions+=1;triggers+=int(trig and mode not in ("fixed","delayed"));events.append((i,n));n=p=mask=bits=unstable=0
        states.append((lastlen,token,n,emissions,triggers))
    return states,events
def allm(rr,mm):
    a,e=parse(rr,mm,"cover");b,f=parse(rr,mm,"count");c,g=parse(rr,mm,"fixed");schedule=[0]*len(rr)
    for i,n in e:schedule[i]=1
    d,z=parse(rr,mm,"delayed",schedule);assert z==[(i+1,n) for i,n in e if i+1<len(rr)]
    return [a,b,c,d],len(z),e,f
def fixture():
    fixtures=checks=different=0
    for alphabet,n in [(range(8),5),((0,1,7),8)]:
        for mm in product(alphabet,repeat=n):
            rr=tuple(i%3-1 for i in range(n));a,_,e,f=allm(rr,mm)
            i=e[0][0] if e else math.inf;j=f[0][0] if f else math.inf
            assert j<=i;different+=int(j<i)
            for t in range(n):
                b,*_=allm(rr[:t+1],mm[:t+1])
                for k in range(4):assert a[k][t]==b[k][-1];checks+=1
            fixtures+=1
    candles=[(o,h,l,c) for o,h,l,c in product(range(1,5),repeat=4) if l<=min(o,c)<=max(o,c)<=h];affine=0
    for a in candles:
        for b in candles:
            assert mark(a,b)==mark(tuple(3*x+5 for x in a),tuple(3*x+5 for x in b));affine+=1
    return fixtures,checks,different,affine
def run(roots):
    fixtures=fixture();rows=read(roots);ts=np.array(sorted(rows));w=np.array([rows[t] for t in ts]);c=w[:,3];u=np.r_[0,(np.diff(c)>0).astype(int)]
    edges=np.r_[0,np.flatnonzero(np.diff(ts)!=3600)+1,len(ts)]
    st=[np.zeros((len(ts),5),dtype=int) for _ in range(4)];pairs=0
    for b,q in zip(edges[:-1],edges[1:]):
        rs=c[b+1:q]-c[b:q-1];mm=[mark(w[t-1],w[t]) for t in range(b+1,q)];allstates,pc,*_=allm(rs,mm);pairs+=pc
        for j in range(4):st[j][b+1:q]=allstates[j]
    valid=np.array([t for t in range(19,len(ts)-1) if ts[t+1]-ts[t-19]==20*3600]);tt=ts[valid+1];y=u[valid+1];last=u[valid]
    stamp=lambda y,m:int(dt.datetime(y,m,1,tzinfo=dt.timezone.utc).timestamp())
    tr=np.flatnonzero(tt<stamp(2019,1));assert np.all(np.diff(tt[tr])==3600) and len(tr)==8740
    a,b,c0,d,lag=st[0][valid],st[1][valid],st[2][valid],st[3][valid],st[0][valid-1]
    assert all(np.min(q[:,0])>=2 and np.max(q[:,0])<=8 for q in (a,b,c0,d,lag))
    names=["LAST","AGE","LENGTH","EMIT","COVER","COUNT-CLOCK","FIX4","CLOCK-LAG","TOKEN-LAG"];sizes=[2,16,14,12,84,84,84,84,84]
    def joint(q):return 42*last+6*(q[:,0]-2)+q[:,1]
    x=np.stack([last,8*last+a[:,2],7*last+a[:,0]-2,6*last+a[:,1],joint(a),joint(b),joint(c0),joint(d),joint(lag)],axis=1)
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

        out.append(dict(name=name,n=k,classes=[int((z==a).sum()) for a in (0,1)],emissions=[int(q[sel][-1,3]-q[sel][0,3]) for q in (a,b,c0,d)],triggers=[int(q[sel][-1,4]-q[sel][0,4]) for q in (a,b,d)],discordance={"COVER_COUNT":int((x[sel,4]!=x[sel,5]).sum()),"COVER_FIXED":int((x[sel,4]!=x[sel,6]).sum()),"COVER_CLOCK":int((x[sel,4]!=x[sel,7]).sum()),"CLOCK_TOKEN":int((x[sel,7]!=x[sel,8]).sum())},results=[dict(name=n,support=int(len(set(x[tr,i]))),ba=ba(dd[i]==z),raw=float((dd[i]==z).mean()),balanced_nll=ba(-np.log(np.where(z,pp[i],1-pp[i]))),vsLAST=cmp(dd[i],dd[0]),vsCOUNT=cmp(dd[i],dd[5]),vsFIX4=cmp(dd[i],dd[6]),vsCLOCK=cmp(dd[i],dd[7]),vsTOKEN=cmp(dd[i],dd[8])) for i,n in enumerate(names)]))
    return dict(fixtures=fixtures,exact_delay_pairs=pairs,hashes=HASHES,train=int(len(tr)),windows=out)
if __name__=="__main__":print(json.dumps(run(sys.argv[1:]),sort_keys=True,indent=2))

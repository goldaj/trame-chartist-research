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
def content(w):
    p=a=0
    for v in w:p+=v;a+=p
    q=sorted(w);n=len(w);md=q[n//2] if n%2 else q[n//2-1]+q[n//2]
    return sign(p),sign(md),sign(2*a-(n+1)*p)
def parse(seq,policy,schedule=None):
    w=[];lastlen=token=emissions=triggers=0;mode=int(policy not in ("med","inverse"));out=[];events=[]
    for i,x in enumerate(seq):
        if policy=="delayed" and i==0:out.append((0,0,0,0,0,mode));continue
        oldmode=mode;w.append(int(x));n=len(w);p=content(w);trig=n>=3 and p[0]*p[2 if mode else 1]<0
        emit=n==4 if policy=="fixed" else bool(schedule[i-1]) if policy=="delayed" else n==8 or trig
        if emit:
            token=9*(p[0]+1)+3*(p[1]+1)+p[2]+1;lastlen=n;emissions+=1;triggers+=int(trig and policy not in ("fixed","delayed"));events.append((i,n));w=[];n=0
            if policy=="route":mode=int(p[1]==p[2])
            if policy=="inverse":mode=int(p[1]!=p[2])
            if policy=="alt":mode=1-mode
        else:assert oldmode==mode
        out.append((lastlen,token,n,emissions,triggers,mode))
    return out,events
from fractions import Fraction
from bisect import bisect_left,bisect_right
from itertools import product

def event(w,x,mode):
    a,b,c=content(w+[x]);k=len(w)+1
    return 1+int(b==c) if k==8 or (k>=3 and a*(c if mode else b)<0) else 0
def thresholds(w):
    pts={Fraction(0)}
    for v in w:pts.update([Fraction(v),Fraction(-v)])
    if w:
        N=sum(w);p=ss=0
        for v in w:p+=v;ss+=p
        C=2*ss-(len(w)+1)*N
        pts.update([Fraction(-N),Fraction(C+N,len(w))])
    return sorted(pts)
def integrate(w,mode,scale,dist):
    pts=thresholds(w);bins=[pts[0]-1]+[x for p,q in zip(pts,pts[1:]) for x in (p,(p+q)/2)]+[pts[-1],pts[-1]+1]
    result=np.zeros((3,2),dtype=int);support=np.zeros((3,2),dtype=bool)
    for i,x in enumerate(bins):
        e=event(w,x,mode);y=int(x>0);support[e,y]=True
        for k,z in enumerate(dist):
            if i==0:count=bisect_left(z,pts[0]/scale)
            elif i==len(bins)-1:count=len(z)-bisect_right(z,pts[-1]/scale)
            elif i%2:count=bisect_right(z,x/scale)-bisect_left(z,x/scale)
            else:count=bisect_left(z,pts[i//2]/scale)-bisect_right(z,pts[i//2-1]/scale)
            assert not count or k==y
            result[e,k]+=count
    assert np.array_equal(result.sum(axis=0),[len(z) for z in dist])
    return result,support
def run(roots):
    fixtures=0;zs=[Fraction(i,3) for i in range(-9,10)];dist=[[z for z in zs if z<=0],[z for z in zs if z>0]]
    for n in range(5):
        for w in product((-2,-1,0,1,2),repeat=n):
            for mode in (0,1):
                for scale in (1,3):
                    a,_=integrate(list(w),mode,scale,dist);b=np.zeros((3,2),dtype=int)
                    for z in zs:b[event(list(w),z*scale,mode),int(z>0)]+=1
                    assert np.array_equal(a,b);fixtures+=1
    rows=read(roots);ts=np.array(sorted(rows));ohlc=np.array([rows[t] for t in ts]);c=ohlc[:,3];sg=np.r_[0,(np.diff(c)>0).astype(int)]
    st=np.zeros((len(ts),6),dtype=int);edges=np.r_[0,np.flatnonzero(np.diff(ts)!=3600)+1,len(ts)]
    for b,q in zip(edges[:-1],edges[1:]):
        a,_=parse(c[b+1:q]-c[b:q-1],"route");st[b+1:q]=a
    valid=np.array([t for t in range(32,len(ts)-1) if ts[t+1]-ts[t-32]==33*3600]);tt=ts[valid+1];y=sg[valid+1];last=sg[valid]
    stamp=lambda y,m:int(dt.datetime(y,m,1,tzinfo=dt.timezone.utc).timestamp())
    from bisect import insort
    names=["LAST-FIX","LAST-ONLINE","CANDIDATE","CUMUL","RECENT16","LAG16","ALL16","RECENT16-PREVSTATE","ORACLE-CANDIDATE"]
    def gate(a,N):
        return len(a)>=10 and sum((1 if ok else -1)/N[k] for k,ok in a)>0
    mock=[(i%2,i>=16) for i in range(32)]
    assert gate(mock[-16:],[16,16]) and not gate(mock[-32:-16],[16,16])
    assert not gate(mock[:9],[16,16])
    assert gate(mock[-16:],[16,16])==gate((mock+[(1,False)])[-17:-1],[16,16])
    N=[0,0];LC=[[0,0],[0,0]];D=[[[],[]],[[],[]]];H=[[],[]];HA=[]
    def baseline(l):return int((LC[1][l]+2)/(N[1]+4)>(LC[0][l]+2)/(N[0]+4))
    def scale(t):return max(1,sum(abs(int(c[j])-int(c[j-1])) for j in range(t-29,t+1)))
    def descriptor(t,l):
        k,mode=map(int,st[t,[2,5]]);w=[int(c[j])-int(c[j-1]) for j in range(t-k+1,t+1)]
        ct,mask=integrate(w,mode,scale(t),D[l]);p=ct/np.array(N)[None,:];b=baseline(l)
        ex=mask.sum(axis=1)==1
        if not p.sum() or not ex.any():return b,b,mask
        p/=p.sum();e=int(np.where(ex,p.sum(axis=1),-1).argmax());return b,int(mask[e,1]),mask
    frozen=None;out={};legal=0;warm=0
    for i,t in enumerate(valid):
        label=int(y[i]);L=int(last[i]);target=int(tt[i])
        group="2019AugSep" if stamp(2019,8)<=target<stamp(2019,10) else "2019NovDec" if stamp(2019,11)<=target<stamp(2020,1) else None
        if group is not None and frozen is None:frozen=[baseline(0),baseline(1)]
        if group is not None and group not in out:out[group]=dict(train_N=list(N),history_at_start=len(HA),records=[])
        if sum(N)>=90 and min(N)>0:
            b,p,mask=descriptor(t,L);flip=b!=p;a=H[p]
            guards=[gate(a,N),gate(a[-16:],N),gate(a[-32:-16],N),gate(HA[-16:],N),gate(a[-18:-2],N)]
            if group is not None:
                v=[frozen[L],b,p,*[p if flip and g else b for g in guards]];v.append(p if flip and p==label else b)
                out[group]["records"].append((label,v))
            G=1+int(st[t+1,5]) if st[t+1,3]>st[t,3] else 0
            assert mask[G,label]
            legal+=1
            if flip:
                a.append((label,p==label));HA.append((label,p==label))
        else:warm+=1
        N[label]+=1;LC[label][L]+=1;insort(D[L][label],Fraction(int(c[t+1])-int(c[t]),scale(t)))
    result=[]
    for j,(name,r) in enumerate(out.items()):
        z=np.array([v[0] for v in r["records"]]);dd=np.array([v[1] for v in r["records"]]).T;k=len(z)
        rng=np.random.default_rng(20261228+j);bi=((rng.integers(0,k,size=(1000,math.ceil(k/24)))[:,:,None]+np.arange(24))%k).reshape(1000,-1)[:,:k]
        def ba(a):return float((a[z==0].mean()+a[z==1].mean())/2)
        def cmp(a,b):
            diff=(a==z).astype(int)-(b==z).astype(int);yy=z[bi];v=diff[bi];nn0=(yy==0).sum(axis=1);nn1=(yy==1).sum(axis=1);ok=(nn0>0)&(nn1>0);bb=.5*((v*(yy==0)).sum(axis=1)[ok]/nn0[ok]+(v*(yy==1)).sum(axis=1)[ok]/nn1[ok])
            return dict(delta=ba(diff),raw_delta=float(diff.mean()),lower=float(np.sort(bb)[int(.05*len(bb))]),repairs=[int(((diff==1)&(z==q)).sum()) for q in (0,1)],harms=[int(((diff==-1)&(z==q)).sum()) for q in (0,1)],flips=int((a!=b).sum()))
        result.append(dict(name=name,n=k,classes=np.bincount(z,minlength=2).tolist(),train_N=r["train_N"],history_at_start=r["history_at_start"],results=[dict(name=n,causal=i<8,ba=ba(dd[i]==z),raw=float((dd[i]==z).mean()),vsFIX=cmp(dd[i],dd[0]),vsONLINE=cmp(dd[i],dd[1]),vsCUMUL=cmp(dd[i],dd[3]),vsLAG=cmp(dd[i],dd[5])) for i,n in enumerate(names)]))
    return dict(fixtures=fixtures,chronology_fixtures=3,hashes=HASHES,warmup=warm,legal_pairs=legal,windows=result)
if __name__=="__main__":print(json.dumps(run(sys.argv[1:]),sort_keys=True,indent=2))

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
    o,hi,lo,cl=ohlc.T;wick=np.sign((hi-np.maximum(o,cl))-(np.minimum(o,cl)-lo)).astype(int);body=np.sign(cl-o).astype(int)
    st=np.zeros((len(ts),6),dtype=int);edges=np.r_[0,np.flatnonzero(np.diff(ts)!=3600)+1,len(ts)]
    for b,q in zip(edges[:-1],edges[1:]):
        a,_=parse(c[b+1:q]-c[b:q-1],"route");st[b+1:q]=a
    valid=np.array([t for t in range(31,len(ts)-1) if ts[t+1]-ts[t-31]==32*3600]);tt=ts[valid+1];y=sg[valid+1];last=sg[valid]
    stamp=lambda y,m:int(dt.datetime(y,m,1,tzinfo=dt.timezone.utc).timestamp())
    tr=np.flatnonzero(tt<stamp(2019,1));assert np.all(np.diff(tt[tr])==3600)
    def scale(t):return max(1,sum(abs(int(c[j])-int(c[j-1])) for j in range(t-29,t+1)))
    scales=np.array([scale(t) for t in valid],dtype=object)
    N=np.bincount(y[tr],minlength=2)
    rr=[Fraction(int(c[t+1])-int(c[t]),int(scales[i])) for i,t in enumerate(valid)]
    D=[[sorted(rr[i] for i in tr if last[i]==l and y[i]==k) for k in (0,1)] for l in (0,1)]
    features=[wick[valid],wick[valid-1],body[valid]]
    groups=[[[[sorted(rr[i] for i in tr if last[i]==l and y[i]==k and f[i]==g) for k in (0,1)] for g in (-1,0,1)] for l in (0,1)] for f in features]
    f=np.stack([np.bincount(last[tr[y[tr]==k]],minlength=2)+2.0 for k in (0,1)]);f/=f.sum(axis=1,keepdims=True)
    ref=f[1]/f.sum(axis=0)
    def pref(t):
        k,mode=map(int,st[t,[2,5]])
        return [int(c[j])-int(c[j-1]) for j in range(t-k+1,t+1)],mode
    names=["LAST","POOL-TOP1","POOL-EXCLUSIVE","WICK-TOP1","WICK-EXCLUSIVE","LAGWICK-TOP1","LAGWICK-EXCLUSIVE","BODY-TOP1","BODY-EXCLUSIVE","WICK-DIRECT","ORACLE"]
    out=[]
    for j,(lo,hi,name) in enumerate([(stamp(2019,8),stamp(2019,10),"2019AugSep"),(stamp(2019,11),stamp(2020,1),"2019NovDec")]):
        sel=np.flatnonzero((tt>=lo)&(tt<hi));z=y[sel];k=len(z);assert np.all(np.diff(tt[sel])==3600)
        base=ref[last[sel]]>.5;pred=[[] for _ in names];aux=[[] for _ in names[1:9]];gtrue=[];extrue=[];parity=0;zero=[0]*4
        for ix,i in enumerate(sel):
            t=valid[i];w,mode=pref(t);g=1+int(st[t+1,5]) if st[t+1,3]>st[t,3] else 0;gtrue.append(g)
            dl=D[last[i]];ct,mask=integrate(w,mode,int(scales[i]),dl);p=ct/N[None,:];p/=p.sum();marg=p.sum(axis=0);assert mask[g,z[ix]];excl=mask.sum(axis=1)==1;extrue.append(bool(excl[g]))
            ps=[p]
            for a,F in enumerate(features):
                d=groups[a][last[i]][int(F[i])+1]
                cc,other=integrate(w,mode,int(scales[i]),d);assert np.array_equal(mask,other)
                cond=np.zeros_like(p)
                for q in (0,1):
                    cond[:,q]=.5*p[:,q]+.5*cc[:,q]/len(d[q])*marg[q] if d[q] else p[:,q]
                assert np.allclose(cond.sum(axis=0),marg,atol=1e-12);ps.append(cond);parity+=1
            pred[0].append(bool(base[ix]))
            for a,pj in enumerate(ps):
                probs=pj.sum(axis=1);zero[a]+=int(probs[g]==0)
                for b,e in enumerate([int(probs.argmax()),int(np.where(excl,probs,-1).argmax()) if excl.any() else -1]):
                    take=e>=0 and excl[e];v=bool(mask[e,1]) if take else bool(base[ix])
                    pred[1+2*a+b].append(v);aux[2*a+b].append((take,e==g,v==z[ix],not bool(base[ix]==z[ix])))
            d=groups[0][last[i]][int(features[0][i])+1]
            pd=(np.array([len(d[0]),len(d[1])])+2.0)/(N+12)
            pred[9].append(pd[1]>pd[0]);pred[10].append(bool(mask[g,1]) if excl[g] else bool(base[ix]))
        dd=np.array(pred,dtype=bool);rng=np.random.default_rng(20261228+j);bi=((rng.integers(0,k,size=(1000,math.ceil(k/24)))[:,:,None]+np.arange(24))%k).reshape(1000,-1)[:,:k]
        def ba(a):return float((a[z==0].mean()+a[z==1].mean())/2)
        def cmp(a,b):
            diff=(a==z).astype(int)-(b==z).astype(int);yy=z[bi];v=diff[bi];nn0=(yy==0).sum(axis=1);nn1=(yy==1).sum(axis=1);ok=(nn0>0)&(nn1>0);bb=.5*((v*(yy==0)).sum(axis=1)[ok]/nn0[ok]+(v*(yy==1)).sum(axis=1)[ok]/nn1[ok])
            return dict(delta=ba(diff),raw_delta=float(diff.mean()),lower=float(np.sort(bb)[int(.05*len(bb))]),repairs=[int(((diff==1)&(z==q)).sum()) for q in (0,1)],harms=[int(((diff==-1)&(z==q)).sum()) for q in (0,1)],flips=int((a!=b).sum()))
        results=[dict(name=n,causal=i<10,ba=ba(dd[i]==z),raw=float((dd[i]==z).mean()),vsLAST=cmp(dd[i],dd[0]),vsPOOL=cmp(dd[i],dd[1+(i-1)%2] if 1<=i<=8 else dd[0]),vsLAGWICK=cmp(dd[i],dd[5+(i-1)%2] if 1<=i<=8 else dd[0]),vsBODY=cmp(dd[i],dd[7+(i-1)%2] if 1<=i<=8 else dd[0])) for i,n in enumerate(names)]
        attribution=[]
        for a,l in zip(aux,names[1:9]):
            v=np.array(a,dtype=bool);take=v[:,0]
            attribution.append(dict(name=l,top1=int(v[:,1].sum()),selected=int(take.sum()),correctE=int((take&v[:,1]).sum()),correctY=int((take&v[:,2]).sum()),baseWrong=int((take&v[:,3]).sum())))
        out.append(dict(name=name,n=k,classes=np.bincount(z,minlength=2).tolist(),actualEvents=np.bincount(gtrue,minlength=3).tolist(),actualExclusive=sum(extrue),direction_marginal_checks=parity,zero_true_event_mass=zero,wick_sign_counts=[int((features[0][sel]==v).sum()) for v in (-1,0,1)],attribution=attribution,results=results))
    return dict(fixtures=fixtures,hashes=HASHES,train=int(len(tr)),windows=out)
if __name__=="__main__":print(json.dumps(run(sys.argv[1:]),sort_keys=True,indent=2))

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
def allm(w):
    a,e=parse(w,"route");b,f=parse(w,"inverse");c,_=parse(w,"alt");d,_=parse(w,"med");g,_=parse(w,"area");h,_=parse(w,"fixed");schedule=[0]*len(w)
    for i,n in e:schedule[i]=1
    k,z=parse(w,"delayed",schedule);assert z==[(i+1,n) for i,n in e if i+1<len(w)]
    return [a,b,c,d,g,h,k],len(z),e,f
def mask_for(w,mode):
    n=len(w);pts={0}
    for v in w:pts.update([v,-v])
    if n:
        N=sum(w);p=ss=0
        for v in w:p+=v;ss+=p
        C=2*ss-(n+1)*N
        pts.update([-N,(C+N)//n])
    vals={min(pts)-1}|pts|{v+1 for v in pts}
    mask=np.zeros((3,2),dtype=bool)
    for v in vals:
        a,b,c=content(w+[v]);k=n+1
        e=1+int(b==c) if k==8 or (k>=3 and a*(c if mode else b)<0) else 0
        mask[e,int(v>0)]=True
    assert mask.any(axis=0).all()
    return mask

def run(roots):
    from itertools import product
    fixtures=0
    for a,b,c,d,e,f in product((0,1,2),repeat=6):
        j=np.array([[a,b,c],[d,e,f]],float)+.5
        pg=j.sum(axis=0)/j.sum()
        p1=j[1]/j.sum(axis=0)
        assert abs(float(pg@p1)-j[1].sum()/j.sum())<1e-12;fixtures+=1
    maskfixtures=0
    for n in range(5):
        for w0 in product((-2,-1,0,1,2),repeat=n):
            w0=list(w0)
            for mode in (0,1):
                brute=np.zeros((3,2),dtype=bool)
                for v in range(-32,33):
                    a,b,c=content(w0+[v]);k=n+1
                    e=1+int(b==c) if k==8 or (k>=3 and a*(c if mode else b)<0) else 0
                    brute[e,int(v>0)]=True
                assert np.array_equal(mask_for(w0,mode),brute)
                maskfixtures+=1
    rows=read(roots);ts=np.array(sorted(rows));w=np.array([rows[t] for t in ts]);c=w[:,3];sg=np.r_[0,(np.diff(c)>0).astype(int)]
    edges=np.r_[0,np.flatnonzero(np.diff(ts)!=3600)+1,len(ts)]
    st=np.zeros((len(ts),6),dtype=int)
    for b,q in zip(edges[:-1],edges[1:]):
        a,_=parse(c[b+1:q]-c[b:q-1],"route")
        st[b+1:q]=a
    valid=np.array([t for t in range(19,len(ts)-1) if ts[t+1]-ts[t-19]==20*3600]);tt=ts[valid+1];y=sg[valid+1];last=sg[valid]
    stamp=lambda y,m:int(dt.datetime(y,m,1,tzinfo=dt.timezone.utc).timestamp())
    tr=np.flatnonzero(tt<stamp(2019,1));assert np.all(np.diff(tt[tr])==3600)
    a=st[valid];lag=st[valid-1];future=st[valid+1]
    assert np.all(a[:,0]>=3) and np.all(a[:,2]<=7)
    g=np.where(future[:,3]>a[:,3],1+future[:,5],0)
    assert np.all(g[a[:,2]==7]>0)
    assert np.all(g[a[:,2]<2]==0)
    x=np.stack([last,8*last+a[:,2],16*last+8*a[:,5]+a[:,2],16*last+8*lag[:,5]+lag[:,2]],axis=1)
    sizes=[2,16,32,32]
    def make_mask(t):
        k,mode=map(int,st[t,[2,5]])
        r=[int(c[j])-int(c[j-1]) for j in range(t-k+1,t+1)]
        return mask_for(r,mode)
    masks=np.array([make_mask(t) for t in valid])
    stale=np.array([make_mask(t-1) for t in valid])
    assert masks[np.arange(len(y)),g,y].all()
    assert masks.any(axis=(1,2)).all()

    def direct(j):
        k=sizes[j];f=np.stack([np.bincount(x[tr[y[tr]==cls],j],minlength=k)+4/k for cls in range(2)]);f/=f.sum(axis=1,keepdims=True)
        return (f[1]/f.sum(axis=0))[x[:,j]]
    N=np.bincount(y[tr],minlength=2)
    weights=len(tr)/(2*N[y[tr]])
    # Balance TRAIN class masses; no score label used in fitting.
    Q=np.full((2,3,2),.5)
    np.add.at(Q,(last[tr],g[tr],y[tr]),weights)
    pcond=Q[:,:,1]/Q.sum(axis=2)
    def mix(j):
        k=sizes[j];F=np.full((k,3),4/(3*k))
        np.add.at(F,(x[tr,j],g[tr]),weights)
        F/=F.sum(axis=1,keepdims=True)
        pg=F[x[:,j]]
        return (pg*pcond[last]).sum(axis=1),pg
    mixp=[mix(j) for j in range(4)]
    pg=mixp[2][1];P=np.stack([1-pcond[last],pcond[last]],axis=2)
    def joint(mask):
        z=pg[:,:,None]*P*mask
        return z[:,:,1].sum(axis=1)/z.sum(axis=(1,2))
    def eventonly(mask):
        z=pg*mask.any(axis=2)
        return (z*pcond[last]).sum(axis=1)/z.sum(axis=1)
    def conditional(mask):
        f=P*mask
        a=f.sum(axis=2);p1=np.divide(f[:,:,1],a,out=np.zeros_like(a),where=a>0)
        z=pg*(a>0)
        return (z*p1).sum(axis=1)/z.sum(axis=1)
    names=["LAST","AGE-DIRECT","MODE-AGE-DIRECT","LAG-DIRECT","MIX-LAST","MIX-AGE","MIX-MODE-AGE","MIX-LAG","EVENT-MASK","JOINT-MASK","CONDITIONAL-MASK","STALE-JOINT","UNIFORM-MASK"]
    ps=np.array([direct(j) for j in range(4)]+[p for p,pg in mixp]+[eventonly(masks),joint(masks),conditional(masks),joint(stale),masks[:,:,1].sum(axis=1)/masks.sum(axis=(1,2))])
    assert ((ps>0)&(ps<1)).all()
    ds=ps>.5;out=[]
    base=ds[0];top1=pg.argmax(axis=1);legal=np.where(masks.any(axis=2),pg,-1).argmax(axis=1)
    lagpg=mixp[3][1];lagselect=np.where(masks.any(axis=2),lagpg,-1).argmax(axis=1)
    stselect=np.where(stale.any(axis=2),pg,-1).argmax(axis=1)
    selections=[top1,legal,stselect,lagselect,g]
    more=["TOP1-EXCL","LEGAL-TOP1-EXCL","STALE-EXCL","LAG-PG-EXCL","ORACLE-EXCL"]
    selm=[masks,masks,stale,masks,masks]
    lookup=[m[np.arange(len(y)),e] for m,e in zip(selm,selections)]
    hard=[np.where(a.sum(axis=1)==1,a[:,1],base) for a in lookup]
    ds=np.concatenate([ds,np.array(hard)],axis=0)

    for j,(lo,hi,name) in enumerate([(stamp(2019,8),stamp(2019,10),"2019AugSep"),(stamp(2019,11),stamp(2020,1),"2019NovDec")]):
        sel=(tt>=lo)&(tt<hi);z=y[sel];dd=ds[:,sel];pp=ps[:,sel];t=tt[sel];k=len(t);assert np.all(np.diff(t)==3600)
        rng=np.random.default_rng(20261228+j);ix=((rng.integers(0,k,size=(1000,math.ceil(k/24)))[:,:,None]+np.arange(24))%k).reshape(1000,-1)[:,:k]
        def ba(a):return float((a[z==0].mean()+a[z==1].mean())/2)
        def cmp(a,b):
            diff=(a==z).astype(int)-(b==z).astype(int);yy=z[ix];v=diff[ix];nn0=(yy==0).sum(axis=1);nn1=(yy==1).sum(axis=1);ok=(nn0>0)&(nn1>0);bb=.5*((v*(yy==0)).sum(axis=1)[ok]/nn0[ok]+(v*(yy==1)).sum(axis=1)[ok]/nn1[ok])
            return dict(delta=ba(diff),raw_delta=float(diff.mean()),lower=float(np.sort(bb)[int(.05*len(bb))]),repairs=[int(((diff==1)&(z==c)).sum()) for c in (0,1)],harms=[int(((diff==-1)&(z==c)).sum()) for c in (0,1)],flips=int((a!=b).sum()))
        group=[dict(name=names[4+i],top1=float((np.argmax(pg[sel],axis=1)==g[sel]).mean()),balanced_target_nll=ba(-np.log(pg[sel][np.arange(k),g[sel]]))) for i,(_,pg) in enumerate(mixp)]
        attribution=[]
        true_exclusive=masks[np.arange(len(y)),g].sum(axis=1)==1
        for label,e,a,pred in zip(more,selections,lookup,hard):
            s=sel&(a.sum(axis=1)==1)
            attribution.append(dict(name=label,selected=int(s.sum()),correctE=int((s&(e==g)).sum()),correctY=int((s&(pred==y)).sum()),exclusiveTrue=int((sel&true_exclusive).sum()),baseWrong=int((s&(base!=y)).sum())))
        out.append(dict(name=name,n=k,attribution=attribution,legalTopChanges=int(((legal!=top1)&sel).sum()),classes=[int((z==a0).sum()) for a0 in (0,1)],group_counts=np.bincount(g[sel],minlength=3).tolist(),group_predictions=group,mask_summary=dict(true_pairs=int(masks[sel][np.arange(k),g[sel],z].sum()),stale_true_pairs=int(stale[sel][np.arange(k),g[sel],z].sum()),changed=int(np.any(masks[sel]!=stale[sel],axis=(1,2)).sum()),possible_pairs=np.bincount(masks[sel].sum(axis=(1,2)),minlength=7).tolist(),exclusive=int(((masks[sel].sum(axis=2)==1).any(axis=1)).sum())),results=[dict(name=n,causal=i<17,ba=ba(dd[i]==z),raw=float((dd[i]==z).mean()),balanced_nll=ba(-np.log(np.where(z,pp[i],1-pp[i]))) if i<13 else None,vsLAST=cmp(dd[i],dd[0]),vsDIRECT=cmp(dd[i],dd[i-4] if 4<=i<8 else dd[0]),vsMIXLAST=cmp(dd[i],dd[4]),vsMIXMODE=cmp(dd[i],dd[6]),vsEVENTMASK=cmp(dd[i],dd[8]),vsSTALE=cmp(dd[i],dd[11]),vsLEGAL=cmp(dd[i],dd[14]),vsSTALEEXCL=cmp(dd[i],dd[15])) for i,n in enumerate(names+more)]))
    return dict(fixtures=fixtures,maskfixtures=maskfixtures,hashes=HASHES,train=int(len(tr)),train_group_counts=np.bincount(g[tr],minlength=3).tolist(),windows=out)
if __name__=="__main__":print(json.dumps(run(sys.argv[1:]),sort_keys=True,indent=2))

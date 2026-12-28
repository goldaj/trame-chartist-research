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
            rows[t]=(lo,hi,c,v)
    return rows



def norm(x):
    s=sum(x);return [v/s for v in x]
def transition(rho):
    return [[(1-rho)/3+(rho if j==(i+1)%3 else 0) for j in range(3)] for i in range(3)]
def model(rho,p):
    return transition(rho),[[1-x,x] for x in p]
def next_state(a,T):return [sum(a[i]*T[i][j] for i in range(3)) for j in range(3)]
def forward(seq,m):
    T,B=m;a=[1/3]*3;aa=[];sc=[]
    for t,z in enumerate(seq):
        if t:a=next_state(a,T)
        q=[a[i]*B[i][z] for i in range(3)];s=sum(q);a=[v/s for v in q];aa.append(a);sc.append(s)
    return aa,sc
def fit(seq,mode):
    m=model(.5,[.2,.5,.8]) if mode==0 else model(.8,[.2,.2,.8]);n=len(seq)
    for it in range(30):
        T,B=m;a,sc=forward(seq,m);b=[[1.,1.,1.] for _ in seq]
        for t in range(n-2,-1,-1):
            z=seq[t+1];v=[B[j][z]*b[t+1][j] for j in range(3)];b[t]=[sum(T[i][j]*v[j] for j in range(3))/sc[t+1] for i in range(3)]
        emissions=[[.5,.5] for _ in range(3)];cycle=0.
        for t,z in enumerate(seq):
            g=norm([a[t][i]*b[t][i] for i in range(3)])
            for i in range(3):emissions[i][z]+=g[i]
            if t<n-1:
                z=seq[t+1];v=[B[j][z]*b[t+1][j] for j in range(3)];xi=norm([a[t][i]*T[i][j]*v[j] for i in range(3) for j in range(3)])
                cycle+=sum(xi[3*i+(i+1)%3] for i in range(3))
        # symmetric pseudo-count total 1.5 on transition groups: .5 successor, 1 non-successor.
        q=(cycle+.5)/(n-1+1.5);rho=max(0.,min(1-1e-12,(3*q-1)/2))
        m=model(rho,[v[1]/sum(v) for v in emissions]);assert all(abs(sum(v)-1)<1e-12 for v in m[0]+m[1])
    return m
def predict(warm,seq,m,prior):
    T,B=m;a=forward(warm,m)[0][-1];out=[]
    for z in seq:
        a=next_state(a,T);p=sum(a[i]*B[i][1] for i in range(3));q=p/prior;r=(1-p)/(1-prior);out.append(q/(q+r));a=norm([a[i]*B[i][z] for i in range(3)])
    return np.array(out)
def moment(seq,k):
    q=np.array(seq,dtype=float);mu=q.mean();return float(np.mean((q[k:]-mu)*(q[:-k]-mu)))
def mom(seq):
    mu=float(np.mean(seq));c1=moment(seq,1);c2=moment(seq,2)
    if not(c1<0 and c2<0):return None,"incompatible first two signs"
    rho=c2/c1;V=-2*c1/rho
    if not(0<rho<1 and 0<V<=2*min(mu,1-mu)**2/3):return None,"infeasible symmetric emissions"
    h=math.sqrt(3*V/2);p=[mu-h,mu,mu+h];assert 0<=min(p)<=max(p)<=1 and abs(-rho*V/2-c1)<1e-12 and abs(-rho*rho*V/2-c2)<1e-12
    return model(rho,p),"feasible"
def run(roots):
    from itertools import product
    fixtures=0
    for rho in (0.,.5,.9):
        m=model(rho,[.2,.5,.8]);T,B=m
        for seq in product((0,1),repeat=4):
            q=0.
            for h in product(range(3),repeat=4):
                z=B[h[0]][seq[0]]/3
                for t in range(1,4):z*=T[h[t-1]][h[t]]*B[h[t]][seq[t]]
                q+=z
            assert abs(q-math.prod(forward(seq,m)[1]))<1e-12;fixtures+=1
    rows=read(roots);ts=np.array(sorted(rows));w=np.array([rows[t] for t in ts]);c=w[:,2];u=np.r_[0,(np.diff(c)>0).astype(int)]
    valid=np.array([t for t in range(10,len(ts)-1) if ts[t+1]-ts[t-10]==11*3600]);tt=ts[valid+1];y=u[valid+1];last=u[valid]
    stamp=lambda y,m:int(dt.datetime(y,m,1,tzinfo=dt.timezone.utc).timestamp())
    tr=np.flatnonzero(tt<stamp(2019,1));assert np.all(np.diff(tt[tr])==3600);seq=y[tr].tolist()
    prior=(sum(seq)+.5)/(len(seq)+1)
    def lookup(x,k):
        f=np.stack([np.bincount(x[tr[y[tr]==cls]],minlength=k)+4/k for cls in range(2)]);f/=f.sum(axis=1,keepdims=True)
        return (f[1]/f.sum(axis=0))[x]
    base=[lookup(last,2),lookup(2*u[valid-1]+last,4),np.full(len(y),.5)]
    names=["LAST","OBS2","IID","CYCLE-A","CYCLE-B","CYCLE-MOM"]
    m0=fit(seq,0);m1=fit(seq,1);m2,status=mom(seq);models=[m0,m1,m2]
    loss=[-sum(map(math.log,forward(seq,m)[1]))/len(seq) for m in (m0,m1)]
    out=[]
    for j,(lo,hi,name) in enumerate([(stamp(2019,8),stamp(2019,10),"2019AugSep"),(stamp(2019,11),stamp(2020,1),"2019NovDec")]):
        sel=(tt>=lo)&(tt<hi);z=y[sel];t=tt[sel];k=len(t);assert np.all(np.diff(t)==3600)
        first=valid[sel][0];warm=u[first-9:first+1].tolist();pp=[q[sel] for q in base]
        for m in models:
            if m is None:pp.append(base[0][sel]);continue
            p=predict(warm,z.tolist(),m,prior);change=z.copy();change[0]=1-change[0];q=predict(warm,change.tolist(),m,prior);assert p[0]==q[0]
            change=z.copy();change[-1]=1-change[-1];q=predict(warm,change.tolist(),m,prior);assert np.array_equal(p,q);pp.append(p)
        pp=np.array(pp);dd=pp>.5;pp=np.clip(pp,1e-12,1-1e-12)
        rng=np.random.default_rng(20261228+j);ix=((rng.integers(0,k,size=(1000,math.ceil(k/24)))[:,:,None]+np.arange(24))%k).reshape(1000,-1)[:,:k]
        def ba(a):return float((a[z==0].mean()+a[z==1].mean())/2)
        def cmp(a,b):
            diff=(a==z).astype(int)-(b==z).astype(int);yy=z[ix];v=diff[ix];nn0=(yy==0).sum(axis=1);nn1=(yy==1).sum(axis=1);ok=(nn0>0)&(nn1>0);bb=.5*((v*(yy==0)).sum(axis=1)[ok]/nn0[ok]+(v*(yy==1)).sum(axis=1)[ok]/nn1[ok])
            return dict(delta=ba(diff),raw_delta=float(diff.mean()),lower=float(np.sort(bb)[int(.05*len(bb))]),repairs=[int(((diff==1)&(z==c)).sum()) for c in (0,1)],harms=[int(((diff==-1)&(z==c)).sum()) for c in (0,1)],flips=int((a!=b).sum()))
        out.append(dict(name=name,n=k,classes=[int((z==a).sum()) for a in (0,1)],results=[dict(name=n,ba=ba(dd[i]==z),raw=float((dd[i]==z).mean()),balanced_nll=ba(-np.log(np.where(z,pp[i],1-pp[i]))),vsLAST=cmp(dd[i],dd[0]),vsOBS2=cmp(dd[i],dd[1])) for i,n in enumerate(names)]))
    return dict(fixtures=fixtures,hashes=HASHES,train=int(len(tr)),gate_status=status,train_emission_nll=loss,train_covariance_signs=[int(np.sign(moment(seq,k))) for k in (1,2,3)],windows=out)
if __name__=="__main__":print(json.dumps(run(sys.argv[1:]),sort_keys=True,indent=2))

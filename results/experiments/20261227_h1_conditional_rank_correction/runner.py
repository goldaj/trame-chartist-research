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
            rows[t]=(lo,hi,c)
    return rows

NAMES=["LAST","ADJACENT","DEPTH","NESTED","ROLL","LAG"]
def contains(a,b):return a[0]<=b[0] and a[1]>=b[1]
def parse(r):
    stack=[];out=[]
    for t,v in enumerate(r):
        while stack and not contains(r[stack[-1]],v):stack.pop()
        stack.append(t);m=stack[0];root=r[m]
        assert all(contains(r[x],r[y]) for x,y in zip(stack,stack[1:]))
        out.append((len(stack),t-m,int(t>0 and contains(r[t-1],v)),int(2*math.log(v[2])>math.log(root[0])+math.log(root[1])),m))
    return out
def block(r):
    st=parse(r);out=[]
    for t in range(15,len(r)-1):
        dep,age,adj,pos,_=st[t];last=int(r[t][2]>r[t-1][2]);a=r[t-7:t+1]
        roll=int(2*math.log(r[t][2])>math.log(min(v[0] for v in a))+math.log(max(v[1] for v in a)))
        dl,al,_,pl,_=st[t-7]
        cat=lambda d,a,p: (min(d,3)-1)*6+(0 if a==0 else 1 if a<=3 else 2)*2+p
        out.append([t,int(r[t+1][2]>r[t][2]),last,last*2+adj,last*3+min(dep,3)-1,last*18+cat(dep,age,pos),last*18+cat(dep,age,roll),last*18+cat(dl,al,pl),dep,age,int(pos!=roll)])
    return np.array(out,dtype=int)

N=["LAST","NESTED","ROLL","LAG","NESTED-RANK","ROLL-RANK","LAG-RANK"]
def scores(tr,te):
    y=tr[:,1];x=tr[:,2:8];e=te[:,2:8];prior=float(y.mean());n=np.bincount(x[:,0],minlength=2);k=np.bincount(x[:,0],weights=y,minlength=2);last=(k+.5)/(n+1)
    def score(data):
        out=[last[data[:,0]]-prior]
        for j in [3,4,5]:
            nn=np.bincount(x[:,j],minlength=36);kk=np.bincount(x[:,j],weights=y,minlength=36);idx=data[:,j];p=(kk[idx]+.5)/(nn[idx]+1);f=nn[idx]<20;p[f]=last[data[f,0]];out.append(p-prior)
        return np.array(out).T
    ts=score(x);es=score(e);r=np.zeros((len(te),3))
    for j in range(3):
        for s in [0,1]:
            a=np.sort(ts[x[:,0]==s,j+1]);v=es[e[:,0]==s,j+1];r[e[:,0]==s,j]=(np.searchsorted(a,v,"left")+np.searchsorted(a,v,"right"))/(2*len(a))
    return es,r
def ba(y,p):return float((np.mean(p[y==0]==0)+np.mean(p[y==1]==1))/2)
def threshold(x,y,global_n):
    order=np.argsort(x,kind="stable");xx=x[order];yy=y[order];n0,n1=global_n
    # Correct mass of predicting all up, then sweep tied groups.
    c0=0;c1=int(yy.sum());best=c1/n1/2;th=-np.inf;i=0;wins=0;neg=0
    while i<len(xx):
        j=i+1
        while j<len(xx) and xx[j]==xx[i]:j+=1
        b=int(yy[i:j].sum());a=j-i-b;wins+=b*(neg+a/2);neg+=a;c0+=a;c1-=b
        val=(c0/n0+c1/n1)/2
        if val>best+1e-14:best=val;th=float(xx[i])
        i=j
    cy=int(y.sum());cn=len(y)-cy
    return th,best,(wins/(cy*cn) if cy and cn else None)
def conditional(x,y,s):
    global_n=np.bincount(y,minlength=2);res=[threshold(x[s==k],y[s==k],global_n) for k in [0,1]]
    return np.array([a[0] for a in res]),sum(a[1] for a in res),[a[2] for a in res]
def run(roots):
    rows=read(roots);ts=sorted(rows);blocks=[]
    for t in ts:
        if not blocks or t!=blocks[-1][-1]+3600:blocks.append([])
        blocks[-1].append(t)
    assert [len(x) for x in blocks]==[8760,1464,1464]
    data=[block([rows[t] for t in b]) for b in blocks]
    tr=data[0];te=np.concatenate(data[1:]);assert len(tr)==8744 and len(te)==2896
    fx=np.array([0.,1.,1.,2.]);y=np.array([0,1,0,1]);s=np.array([0,0,1,1]);th,ceil,auc=conditional(fx,y,s);br=max(ba(y,fx>np.array([a,b])[s]) for a in [-np.inf,0,1,2] for b in [-np.inf,0,1,2]);assert abs(ceil-br)<1e-12
    a=np.sort(np.array([1.,1.,3.,4.]));assert (np.searchsorted(a,1,"left")+np.searchsorted(a,1,"right"))/(2*len(a))==.25
    q=np.array([(dt.datetime.fromtimestamp(blocks[0][t+1]+3600-1,tz=dt.timezone.utc).month-1)//3 for t in tr[:,0]])
    oo=[];ors=[];oy=[];os=[]
    for k in [1,2,3]:
        x=tr[q<k];e=tr[q==k];p,r=scores(x,e);oo.append(p);ors.append(r);oy.append(e[:,1]);os.append(e[:,2])
    oo=np.concatenate(oo);ors=np.concatenate(ors);oy=np.concatenate(oy);os=np.concatenate(os);p,r=scores(tr,te);z=te[:,1];g=te[:,2]
    # Check scoring of first test row does not depend on other test rows.
    p1,r1=scores(tr,te[:1]);assert np.array_equal(p1,p[:1]) and np.array_equal(r1,r[:1])
    thresholds=[conditional(ors[:,j],oy,os)[0] for j in range(3)]
    pred=np.concatenate([(p>0).T,np.array([r[:,j]>thresholds[j][g] for j in range(3)])],axis=0);base=pred[0]
    rng=np.random.default_rng(20261227);parts=[]
    for i,d in enumerate(data[1:]):
        n=len(d);a=rng.integers(0,n,size=(1000,int(np.ceil(n/24))));parts.append(((a[:,:,None]+np.arange(24))%n).reshape(1000,-1)[:,:n]+sum(len(b) for b in data[1:i+1]))
    ix=np.concatenate(parts,axis=1);yy=z[ix];n0=(yy==0).sum(axis=1);n1=(yy==1).sum(axis=1);result=[]
    for j,name in enumerate(N):
        v=pred[j];delta=(v==z).astype(int)-(base==z).astype(int);d=delta[ix];ds=np.sort(((d*(yy==0)).sum(axis=1)/n0+(d*(yy==1)).sum(axis=1)/n1)/2);result.append({"name":name,"ba":ba(z,v),"delta":ba(z,v)-ba(z,base),"lower":float(ds[49]),"repairs":int((delta==1).sum()),"harms":int((delta==-1).sum()),"flips":int((v!=base).sum())})
    diag=[]
    global_n=np.bincount(z,minlength=2)
    for j,name in enumerate(N[1:4]):
        _,v,auc=conditional(p[:,j+1],z,g);_,rv,ra=conditional(r[:,j],z,g)
        assert abs(v-rv)<1e-12 and np.allclose(auc,ra),"rank invariance"
        _,glob,ga=threshold(p[:,j+1],z,global_n);assert v+1e-12>=glob
        diag.append({"name":name,"global_oracle":glob,"conditional_oracle":v,"conditional_auc":auc,"global_auc":ga})
    return {"fixtures":"PASS","train":len(tr),"monitor":len(te),"oof":len(oy),"results":result,"ranking_diagnostics":diag}
if __name__=="__main__":print(json.dumps(run(sys.argv[1:]),sort_keys=True,indent=2))

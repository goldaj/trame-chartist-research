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
HASHES={m:h for m,h in HASHES.items() if m.startswith('2018-')}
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
def rec(w):
    p=lo=hi=last=changes=0
    for v in w:
        p+=v;s=1 if p>hi else -1 if p<lo else 0
        if s:
            if last and last!=s:changes+=1
            last=s;hi=max(hi,p);lo=min(lo,p)
    return last,changes,p
def parse(seq,mode,schedule=None):
    w=[];token=lastlen=count=triggers=0;out=[];events=[]
    for i,x in enumerate(seq):
        if mode=="delayed" and i==0:out.append((0,0,0,0,0));continue
        w.append(int(x));n=len(w);trig=n>=3 and rec([sign(v) for v in w] if mode=="unit" else w)[1]>=(1 if mode=="one" else 2)
        emit=n==4 if mode=="fixed" else bool(schedule[i-1]) if mode=="delayed" else n==8 or trig
        if emit:
            z,_,k=rec(w);token=3*(sign(k)+1)+z+1;lastlen=n;count+=1;triggers+=int(trig and mode not in ("fixed","delayed"));events.append((i,n));w=[];n=0
        out.append((lastlen,token,n,count,triggers))
    return out,events
def allm(w):
    a,e=parse(w,"two");b,f=parse(w,"one");anti,g=parse(w,"unit");c,h=parse(w,"fixed");schedule=[0]*len(w)
    for i,n in e:schedule[i]=1
    d,z=parse(w,"delayed",schedule);assert z==[(i+1,n) for i,n in e if i+1<len(w)]
    return [a,b,anti,c,d],len(z)
def run(roots):
    from itertools import product
    fixtures=checks=0
    for tup in product((-1,0,1),repeat=8):
        a,_=allm(tup);mirror,_=allm(tuple(-v for v in tup))
        for i in range(8):
            v,_=allm(tup[:i+1])
            for j in range(5):
                assert a[j][i]==v[j][-1];assert a[j][i][0]==mirror[j][i][0] and (not a[j][i][0] or a[j][i][1]+mirror[j][i][1]==8);checks+=1
        fixtures+=5
    rows=read(roots);ts=np.array(sorted(rows));w=np.array([rows[t] for t in ts]);c=w[:,3];u=np.r_[0,(np.diff(c)>0).astype(int)]
    edges=np.r_[0,np.flatnonzero(np.diff(ts)!=3600)+1,len(ts)]
    st=[np.zeros((len(ts),5),dtype=int) for _ in range(5)];pairs=0
    for b,q in zip(edges[:-1],edges[1:]):
        rs=c[b+1:q]-c[b:q-1];allstates,pc=allm(rs);pairs+=pc
        for j in range(5):st[j][b+1:q]=allstates[j]
    valid=np.array([t for t in range(19,len(ts)-1) if ts[t+1]-ts[t-19]==20*3600]);tt=ts[valid+1];y=u[valid+1];last=u[valid]
    stamp=lambda y,m:int(dt.datetime(y,m,1,tzinfo=dt.timezone.utc).timestamp())
    tr=np.flatnonzero(tt<stamp(2019,1));assert np.all(np.diff(tt[tr])==3600)
    a,b,anti,c0,d,lag=st[0][valid],st[1][valid],st[2][valid],st[3][valid],st[4][valid],st[0][valid-1]
    assert all(np.min(q[:,0])>=3 and np.max(q[:,0])<=8 for q in (a,b,anti,c0,d,lag))
    names=["LAST","AGE","LENGTH","EMIT","TWO-SWITCH","ONE-SWITCH","UNIT-CLOCK","FIX4","CLOCK-LAG","TOKEN-LAG"];sizes=[2,16,12,18,108,108,108,108,108,108]
    def joint(q):return 54*last+9*(q[:,0]-3)+q[:,1]
    x=np.stack([last,8*last+a[:,2],6*last+a[:,0]-3,9*last+a[:,1],joint(a),joint(b),joint(anti),joint(c0),joint(d),joint(lag)],axis=1)

    # TRAIN only. Prior mass 4 per class, represented by numerator under uniform K.
    assert len(valid)==len(tr) and len(tr)==8740
    N=[int((y==k).sum()) for k in (0,1)]
    def counts(j,k):
        return [np.bincount(x[y==c,j],minlength=k).tolist() for c in (0,1)]
    def decision(a0,a1,K):
        return (a1*K+4)*(N[0]+4)>(a0*K+4)*(N[1]+4)
    def margin(a0,a1,K):
        return (a1*K+4)*(N[0]+4)-(a0*K+4)*(N[1]+4)
    lastcounts=counts(0,2);base=[decision(lastcounts[0][j],lastcounts[1][j],2) for j in range(2)]
    def legal_keys(mode):
        allpairs=[0,2,3,4,5,6,8]
        inner=[]
        for n in range(3,9):
            if mode=="FIX4":q=allpairs if n==4 else []
            elif mode=="UNIT-CLOCK":q=allpairs if n>=6 else []
            elif mode=="CLOCK-LAG":q=allpairs
            elif mode=="ONE-SWITCH":q=allpairs if n in (3,8) else [0,8]
            else:q=allpairs if n==8 else [0,8]
            inner.extend(9*(n-3)+k for k in q)
        return inner+[54+k for k in inner]
    out=[]
    for j in range(1,len(names)):
        K=sizes[j];co=counts(j,K)
        support=list(range(K)) if j<4 else legal_keys(names[j])
        assert all(co[0][k]+co[1][k]==0 for k in range(K) if k not in support)
        seen=[k for k in support if co[0][k]+co[1][k]>0]
        def own(k):return k//(K//2)
        diff=[k for k in support if decision(co[0][k],co[1][k],K)!=base[own(k)]]
        changed=[k for k in support if decision(co[0][k],co[1][k],K)!=decision(co[0][k],co[1][k],len(support))]
        out.append(dict(name=names[j],nominal=K,legal=len(support),seen=len(seen),divergent=len(diff),divergent_seen=len(set(diff)&set(seen)),divergent_train=sum(co[0][k]+co[1][k] for k in diff),prior_changes=len(changed),prior_changes_seen=len(set(changed)&set(seen)),prior_changes_train=sum(co[0][k]+co[1][k]for k in changed),ties=sum(margin(co[0][k],co[1][k],K)==0 for k in support)))
    return dict(train=len(tr),classes=N,fixtures=fixtures,checks=checks,exact_delay_pairs=pairs,hashes=HASHES,base=list(map(int,base)),results=out)
if __name__=="__main__":print(json.dumps(run(sys.argv[1:]),sort_keys=True,indent=2))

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
HASHES={m:h for m,h in HASHES.items() if m.startswith("2018-")}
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





def pair(w,mode):
    seen=set();repeat=False
    for i in range(1,len(w)):
        a,b=w[i-1]+1,w[i]+1
        k=(min(a,b),max(a,b)) if mode=="undirected" else b if mode=="vertex" else (a,b)
        repeat|=k in seen;seen.add(k)
    return repeat,len(seen)
def parse(seq,mode,schedule=None):
    w=[];token=lastlen=count=triggers=0;out=[];events=[]
    for i,x in enumerate(seq):
        if mode=="delayed" and i==0:out.append((0,0,0,0,0));continue
        w.append(int(x));n=len(w);trig=n>=3 and pair(w,mode)[0]
        emit=n==4 if mode=="fixed" else bool(schedule[i-1]) if mode=="delayed" else n==8 or trig
        if emit:
            k=pair(w,"directed")[1];token=3*(int(np.sign(sum(w)))+1)+(0 if k<=2 else 1 if k<=4 else 2);lastlen=n;count+=1;triggers+=int(trig and mode!="fixed");events.append((i,n));w=[];n=0
        out.append((lastlen,token,n,count,triggers))
    return out,events
def allm(w):
    a,e=parse(w,"directed");b,f=parse(w,"undirected");anti,g=parse(w,"vertex");c,h=parse(w,"fixed");schedule=[0]*len(w)
    for i,n in e:schedule[i]=1
    d,z=parse(w,"delayed",schedule);assert z==[(i+1,n) for i,n in e if i+1<len(w)]
    return [a,b,anti,c,d],len(z)
def run(roots):
    from itertools import product
    fixtures=checks=0
    for tup in product((-1,0,1),repeat=8):
        a,_=allm(tup)
        for i in range(8):
            v,_=allm(tup[:i+1])
            for j in range(5):
                assert a[j][i]==v[j][-1];checks+=1
        fixtures+=5
    rows=read(roots);ts=np.array(sorted(rows));w=np.array([rows[t] for t in ts]);c=w[:,2];u=np.r_[0,(np.diff(c)>0).astype(int)]
    edges=np.r_[0,np.flatnonzero(np.diff(ts)!=3600)+1,len(ts)]
    st=[np.zeros((len(ts),5),dtype=int) for _ in range(5)];pairs=0
    for b,q in zip(edges[:-1],edges[1:]):
        rs=np.sign(c[b+1:q]-c[b:q-1]);allstates,pc=allm(rs);pairs+=pc
        for j in range(5):st[j][b+1:q]=allstates[j]
    valid=np.array([t for t in range(19,len(ts)-1) if ts[t+1]-ts[t-19]==20*3600]);tt=ts[valid+1];y=u[valid+1];last=u[valid]
    stamp=lambda y,m:int(dt.datetime(y,m,1,tzinfo=dt.timezone.utc).timestamp())
    tr=np.flatnonzero(tt<stamp(2019,1));assert np.all(np.diff(tt[tr])==3600)
    a,b,anti,c0,d,lag=st[0][valid],st[1][valid],st[2][valid],st[3][valid],st[4][valid],st[0][valid-1]
    assert all(np.min(q[:,0])>=3 and np.max(q[:,0])<=8 for q in (a,b,anti,c0,d,lag))
    names=["LAST","AGE","LENGTH","EMIT","DIRECTED","UNDIRECTED","VERTEX","FIX4","CLOCK-LAG","TOKEN-LAG"];sizes=[2,16,12,18,108,108,108,108,108,108]
    def joint(q):return 54*last+9*(q[:,0]-3)+q[:,1]
    x=np.stack([last,8*last+a[:,2],6*last+a[:,0]-3,9*last+a[:,1],joint(a),joint(b),joint(anti),joint(c0),joint(d),joint(lag)],axis=1)
    from fractions import Fraction
    legal=[set() for _ in range(5)]
    def field(w):
        k=pair(w,"directed")[1]
        return 9*(len(w)-3)+3*(int(np.sign(sum(w)))+1)+(0 if k<=2 else 1 if k<=4 else 2)
    for w in product((-1,0,1),repeat=8):
        for j,m in enumerate(("directed","undirected","vertex","fixed")):
            _,ev=parse(w,m);legal[j].add(field(w[:ev[0][1]]))
        for t0 in range(3,9):legal[4].add(field(w[:t0]))
    supports=[s|{q+54 for q in s} for s in [*legal,legal[0]]]
    n=[int(np.sum(y[tr]==k)) for k in (0,1)];assert len(tr)==8740
    def score(a,b,k,N):
        return (b*k+4)*(N[0]+4)-(a*k+4)*(N[1]+4)
    fixtures2=0
    for N0 in range(1,9):
        for N1 in range(1,9):
            for a0 in range(N0+1):
                for b0 in range(N1+1):
                    for k in (2,12,24,36,46,84,108):
                        p=Fraction(b0*k+4,k*(N1+4))-Fraction(a0*k+4,k*(N0+4))
                        assert (p>0)==(score(a0,b0,k,[N0,N1])>0) and (p==0)==(score(a0,b0,k,[N0,N1])==0);fixtures2+=1
    counts=[np.bincount(x[tr[y[tr]==c],0],minlength=2) for c in (0,1)]
    last=[score(int(counts[0][q]),int(counts[1][q]),2,n)>0 for q in range(2)]
    groups=[tr[(tt[tr]>=stamp(2018,1+3*j))&(tt[tr]<(stamp(2018,1+3*(j+1)) if j<3 else stamp(2019,1)))] for j in range(4)]
    def cellscore(g,j,k):
        N=[int(np.sum(y[g]==c)) for c in (0,1)]
        f=np.stack([np.bincount(x[g[y[g]==c],j],minlength=108 if j else 2) for c in (0,1)])
        z=[score(int(f[0,q]),int(f[1,q]),k,N) for q in range(f.shape[1])]
        return f,z
    nfull,lfull=cellscore(tr,0,2);lq=[cellscore(g,0,2)[1] for g in groups]
    assert all([(v>0)==(lfull[i]>0) for z in lq for i,v in enumerate(z)])
    out=[]
    for i,s in enumerate(supports):
        j=4+i;f,p=cellscore(tr,j,len(s));qs=[cellscore(g,j,len(s)) for g in groups];loo=[cellscore(np.concatenate([g for q,g in enumerate(groups) if q!=k]),j,len(s)) for k in range(4)]
        dif=[q for q in s if (p[q]>0)!=(lfull[q//54]>0)]
        seen=[q for q in dif if f[:,q].sum()>0]
        allseen=[q for q in dif if all(v[:,q].sum()>0 for v,z in qs)]
        consistent=[q for q in allseen if all(z[q]!=0 and (z[q]>0)==(p[q]>0) for v,z in qs)]
        supported=[q for q in consistent if all(min(v[:,q])>=5 for v,z in qs)]
        loostable=[q for q in seen if all(z[q]!=0 and (z[q]>0)==(p[q]>0) and v[:,q].sum()>0 for v,z in loo)]
        out.append(dict(name=names[j],legal=len(s),full_differences=len(dif),seen_differences=len(seen),seen_every_quarter=len(allseen),same_direction_every_quarter=len(consistent),min5_per_class_every_quarter=len(supported),leave_one_quarter_stable=len(loostable),full_different_train=int(np.isin(x[tr,j],dif).sum()),stable_train=int(np.isin(x[tr,j],supported).sum()),loo_stable_train=int(np.isin(x[tr,j],loostable).sum()),quarter_support_totals=[int(np.isin(x[g,j],dif).sum()) for g in groups]))
    return dict(train=len(tr),quarter_sizes=[len(g) for g in groups],hashes=HASHES,exact_fixtures=fixtures2,last_orientation=[v>0 for v in lfull],all_quarter_orientations_agree=True,results=out)
if __name__=="__main__":print(json.dumps(run(sys.argv[1:]),sort_keys=True,indent=2))

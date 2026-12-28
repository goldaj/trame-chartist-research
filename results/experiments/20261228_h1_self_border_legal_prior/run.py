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





def border(w,mode):
    for k in range(len(w)//2,1,-1):
        p=w[:k];suffix=w[-k:]
        ref=[-x for x in p] if mode=="anti" else p[::-1] if mode=="mirror" else p
        if suffix==ref:return k
    return 0
def parse(seq,mode,schedule=None):
    w=[];token=lastlen=count=triggers=0;out=[];events=[]
    for i,x in enumerate(seq):
        if mode=="delayed" and i==0:out.append((0,0,0,0,0));continue
        w.append(int(x));n=len(w);trig=n>=4 and border(w,mode)>0
        emit=n==4 if mode=="fixed" else bool(schedule[i-1]) if mode=="delayed" else n==8 or trig
        if emit:
            k=border(w,"repeat");token=3*(int(np.sign(sum(w)))+1)+(0 if k==0 else 1 if k==2 else 2);lastlen=n;count+=1;triggers+=int(trig and mode!="fixed");events.append((i,n));w=[];n=0
        out.append((lastlen,token,n,count,triggers))
    return out,events
def allm(w):
    a,e=parse(w,"repeat");b,f=parse(w,"mirror");anti,g=parse(w,"anti");c,h=parse(w,"fixed");schedule=[0]*len(w)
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
    assert all(np.min(q[:,0])>=4 and np.max(q[:,0])<=8 for q in (a,b,anti,c0,d,lag))
    names=["LAST","AGE","LENGTH","EMIT","BORDER","MIRROR","ANTI","FIX4","CLOCK-LAG","TOKEN-LAG"];sizes=[2,16,10,18,90,90,90,90,90,90]
    def joint(q):return 45*last+9*(q[:,0]-4)+q[:,1]
    x=np.stack([last,8*last+a[:,2],5*last+a[:,0]-4,9*last+a[:,1],joint(a),joint(b),joint(anti),joint(c0),joint(d),joint(lag)],axis=1)
    legal=[set() for _ in range(5)]
    def field(w):
        k=border(w,"repeat");return 9*(len(w)-4)+3*(int(np.sign(sum(w)))+1)+(0 if k==0 else 1 if k==2 else 2)
    for w in product((-1,0,1),repeat=8):
        for j,m in enumerate(("repeat","mirror","anti","fixed")):
            a0,ev=parse(w,m);legal[j].add(field(w[:ev[0][1]]))
        for t0 in range(4,9):legal[4].add(field(w[:t0]))
    supports=[s|{q+45 for q in s} for s in [*legal,legal[0]]]
    for j,s in enumerate(supports):assert set(x[:,4+j])<=s
    oldx=x.copy();source=[0]+[j for j in range(4,10) for _ in (0,1)]
    names=["LAST"]+[n+"-"+m for n in ("BORDER","MIRROR","ANTI","FIX4","CLOCK-LAG","TOKEN-LAG") for m in ("NOMINAL","LEGAL")]
    sizes=[2]+[90]*12;x=oldx[:,source];ps=[]
    for j,k in enumerate(sizes):
        s=supports[(j-2)//2] if j>0 and j%2==0 else set(range(k));prior=np.array([4/len(s) if q in s else 0 for q in range(k)])
        f=np.stack([np.bincount(x[tr[y[tr]==cls],j],minlength=k)+prior for cls in range(2)]);f/=f.sum(axis=1,keepdims=True)
        den=f.sum(axis=0);p=np.divide(f[1],den,out=np.zeros_like(den),where=den>0);ps.append(p[x[:,j]])
    ps=np.array(ps);ds=ps>.5;out=[]
    for j,(lo,hi,name) in enumerate([(stamp(2019,8),stamp(2019,10),"2019AugSep"),(stamp(2019,11),stamp(2020,1),"2019NovDec")]):
        sel=(tt>=lo)&(tt<hi);z=y[sel];dd=ds[:,sel];pp=ps[:,sel];t=tt[sel];k=len(t);assert np.all(np.diff(t)==3600)
        rng=np.random.default_rng(20261228+j);ix=((rng.integers(0,k,size=(1000,math.ceil(k/24)))[:,:,None]+np.arange(24))%k).reshape(1000,-1)[:,:k]
        def ba(a):return float((a[z==0].mean()+a[z==1].mean())/2)
        def cmp(a,b):
            diff=(a==z).astype(int)-(b==z).astype(int);yy=z[ix];v=diff[ix];nn0=(yy==0).sum(axis=1);nn1=(yy==1).sum(axis=1);ok=(nn0>0)&(nn1>0);bb=.5*((v*(yy==0)).sum(axis=1)[ok]/nn0[ok]+(v*(yy==1)).sum(axis=1)[ok]/nn1[ok])
            return dict(delta=ba(diff),raw_delta=float(diff.mean()),lower=float(np.sort(bb)[int(.05*len(bb))]),repairs=[int(((diff==1)&(z==c)).sum()) for c in (0,1)],harms=[int(((diff==-1)&(z==c)).sum()) for c in (0,1)],flips=int((a!=b).sum()))

        out.append(dict(name=name,n=k,classes=[int((z==a).sum()) for a in (0,1)],emissions=[int(q[sel][-1,3]-q[sel][0,3]) for q in (a,b,anti,c0,d)],triggers=[int(q[sel][-1,4]-q[sel][0,4]) for q in (a,b,anti,d)],discordance={"BORDER_MIRROR":int((oldx[sel,4]!=oldx[sel,5]).sum()),"BORDER_ANTI":int((oldx[sel,4]!=oldx[sel,6]).sum()),"BORDER_CLOCK":int((oldx[sel,4]!=oldx[sel,8]).sum()),"CLOCK_TOKEN":int((oldx[sel,8]!=oldx[sel,9]).sum())},results=[dict(name=n,support=int(len(set(x[tr,i]))),ba=ba(dd[i]==z),raw=float((dd[i]==z).mean()),balanced_nll=ba(-np.log(np.where(z,pp[i],1-pp[i]))),vsLAST=cmp(dd[i],dd[0]),vsNominal=cmp(dd[i],dd[i-1] if i>0 and i%2==0 else dd[i]),prob_shift_nominal=float(np.max(np.abs(pp[i]-pp[i-1]))) if i>0 and i%2==0 else 0.) for i,n in enumerate(names)]))
    return dict(fixtures=fixtures,checks=checks,exact_delay_pairs=pairs,hashes=HASHES,train=int(len(tr)),legal_sizes=[len(s) for s in supports],windows=out)
if __name__=="__main__":print(json.dumps(run(sys.argv[1:]),sort_keys=True,indent=2))

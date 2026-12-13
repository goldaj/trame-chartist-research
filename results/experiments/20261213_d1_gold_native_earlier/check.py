from pathlib import Path
from hashlib import sha256
import csv,io,json,zipfile,sys
import numpy as np
from scipy.special import expit,logit
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from research.s3r_d1.compass_d1 import daily,cohort,DAY,END
H=3600
SPLIT=int(np.datetime64("2021-01-01","s").astype(int))
STOP=int(np.datetime64("2021-07-01","s").astype(int))
PAIRS=["BTCUSDT","PAXGUSDT"]
def archive(paths,symbol):
    sol={};pins={};rejected={}
    for suffix in [f"2020-{i:02d}" for i in range(9,13)]+[f"2021-{i:02d}" for i in range(1,7)]:
        name=symbol+"-1h-"+suffix+".zip"
        picks=[p/name for p in paths if (p/name).is_file()];assert len(picks)==1
        p=picks[0];b=p.read_bytes()
        line=Path(str(p)+".CHECKSUM").read_text().split();assert len(line)==2 and line[1]==name
        fp=sha256(b).hexdigest();assert fp==line[0];pins[suffix]=fp
        A=int(np.datetime64(suffix,"s").astype(int))
        B=int((np.datetime64(suffix,"M")+np.timedelta64(1,"M")).astype("datetime64[s]").astype(int))
        with zipfile.ZipFile(io.BytesIO(b)) as z:
            fl=z.namelist();assert len(fl)==1
            prev=-1
            for row in csv.reader(io.StringIO(z.read(fl[0]).decode())):
                if row[0].lower() in ("open_time","opentime"):continue
                u,v=int(row[0]),int(row[6]); assert u%3600000==0 and A<=u//1000<B
                if v!=u+3599999:
                    rejected.setdefault(suffix,[]).append(v-u)
                    continue
                t=(v+1)//1000
                assert t not in sol and t>prev;prev=t
                sol[t]=float(row[4])
    t=np.array(sorted(sol));return t,np.array([sol[v] for v in t]),pins,rejected
def native(t,p):
    d,b=daily(t-H,p);i=cohort(d);c=b[:,-1];a=b[i,22]
    assert np.all(d[i]-d[i-20]==20*DAY)
    f=np.c_[tuple(np.sign(a[:,None]-c[i[:,None]-np.arange(1,k+1)]).mean(1) for k in (1,5,20))]
    prior=c[i[:,None]-np.arange(14,0,-1)]
    ret=np.diff(np.log(np.c_[prior,a]),axis=1)
    G=np.maximum(ret,0).sum(1);L=np.maximum(-ret,0).sum(1)
    RSI=np.divide(G-L,G+L,out=np.zeros_like(G),where=G+L>0)
    X=np.c_[f,RSI]
    M=np.c_[tuple(np.sign(a[:,None]-b[i,22-k:22]).mean(1) for k in (3,6,12,22))]
    return d[i],c[i+1]>c[i],X,np.c_[X,M]
def model(x,y):
    s=StandardScaler().fit(x)
    r=LogisticRegression(C=.1,max_iter=400,tol=1e-10).fit(s.transform(x),y)
    return lambda v:r.decision_function(s.transform(v))
def main():
    root=Path(sys.argv[1])
    folders=[[root/"crossvenue02"],[root/"gold803/source"]]
    data=[];pins={};rejected={};hourly=[]
    for f,s in zip(folders,PAIRS):
        t,x,M,rej=archive(f,s); pins[s]=M; rejected[s]=rej
        hourly.append((t,x))
        T,Y,A,B=native(t,x)
        n=T[40]
        z=t<=n
        x2=x.copy();x2[t==n]*=10
        # The midnight price affects labels but not the 23:00 descriptors at that origin.
        zz,_,F,G=native(t,x2)
        pos=np.searchsorted(zz,n)
        np.testing.assert_array_equal(A[40],F[pos]);np.testing.assert_array_equal(B[40],G[pos])
        data.append((T,Y,A,B))
    time=data[0][0]
    for T,*_ in data[1:]:time=np.intersect1d(time,T)
    cold=np.intersect1d(hourly[0][0],hourly[1][0])
    pr=[p[np.searchsorted(t,cold)] for t,p in hourly]
    RT,_,_,ratio=native(cold,pr[0]/pr[1])
    ix=np.searchsorted(RT,time);assert np.array_equal(RT[ix],time)
    ratio=ratio[ix]
    blocks=[]
    for T,y,F,G in data:
        j=np.searchsorted(T,time);assert np.array_equal(T[j],time)
        blocks.append((y[j],F[j],G[j]))
    tr=time+DAY<SPLIT-20*DAY;te=(time>=SPLIT)&(time+DAY<STOP)
    assert all(len(np.unique(y[k]))==2 for y,_,_ in blocks for k in (tr,te))
    mo=time[te].astype("datetime64[s]").astype("datetime64[M]")
    cells=[np.flatnonzero(mo==j) for j in np.unique(mo)]
    rng=np.random.default_rng(20261213)
    draws=[np.concatenate([cells[i] for i in rng.integers(len(cells),size=len(cells))]) for _ in range(1000)]
    R={}
    for k,(y,F,G) in enumerate(blocks):
        v=float(y[tr].mean());i=1 if k==0 else 0
        yy,_,GG=blocks[i];w=float(yy[tr].mean())
        A=expit(model(F[tr],y[tr])(F[te]))
        B=expit(model(G[tr],y[tr])(G[te]))
        C=expit(model(GG[tr],yy[tr])(G[te])+logit(v)-logit(w))
        b=y[te]
        def score(hit,j):
            good=b[j]
            a=hit[j]
            return float((a[good].mean()+a[~good].mean())/2)
        hits=[(p>v)==b for p in (A,B,C)]
        res=[]
        Q=[A,B,C]
        if k==0:
            D=expit(model(ratio[tr],y[tr])(ratio[te]))
            Q.append(D);hits.append((D>v)==b)
        for p,h in zip(Q,hits):
            z=np.array([score(h,d)-score(hits[0],d) for d in draws])
            res.append(dict(repairs=int((~hits[0]&h).sum()),harms=int((hits[0]&~h).sum()),ba=score(h,np.arange(len(h))),brier=float(np.mean((p-b)**2)),ci=np.quantile(z,[.025,.975]).tolist()))
        R[PAIRS[k]]=res
    print(json.dumps(dict(train=int(sum(tr)),test=int(sum(te)),different_native=int(sum(blocks[0][0][te]!=blocks[1][0][te])),metrics=R,pins=pins,gaps=rejected)))
if __name__=="__main__":main()

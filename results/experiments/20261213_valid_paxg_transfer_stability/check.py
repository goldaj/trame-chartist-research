from pathlib import Path
from hashlib import sha256
import csv,io,json,zipfile,sys
import numpy as np
from scipy.special import expit,logit
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from research.s3r_d1.compass_d1 import daily,cohort,DAY,END
H=3600
SPLIT=int(np.datetime64("2021-07-01","s").astype(int))
START=int(np.datetime64("2021-01-01","s").astype(int))
PAIRS=["BTCUSDT","PAXGUSDT"]
def archive(paths,symbol):
    sol={};pins={};rejected={}
    for month in range(1,13):
        suffix=f"2021-{month:02d}"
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
    tr=time+DAY<SPLIT-20*DAY;te=(time>=SPLIT)&(time+DAY<END)
    mo=time[te].astype("datetime64[s]").astype("datetime64[M]")
    assert (sum(tr),sum(te))==(68,132)
    y,F,G=blocks[0]
    yy,_,GG=blocks[1]
    b=y[te]
    v=float(y[tr].mean());w=float(yy[tr].mean())
    A=expit(model(F[tr],y[tr])(F[te]))
    def tx(x):
        return expit(model(GG[tr],x)(G[te])+logit(v)-logit(w))
    C=tx(yy[tr])
    ref=(A>v)==b;hit=(C>v)==b
    W=np.where(b,.5/sum(b),.5/sum(~b))
    def ba(h,j):
        z=b[j];a=h[j]
        assert z.any() and (~z).any()
        return .5*(a[z].mean()+a[~z].mean())
    qq=float(W@hit);a0=float(W@ref)
    assert abs(qq-.5804227941176471)<1e-12 and abs(a0-.5298713235294117)<1e-12
    months={}
    for m in np.unique(mo):
        g=mo==m
        months[str(m)]=dict(n=int(g.sum()),repairs=int(sum(g&hit&~ref)),harms=int(sum(g&ref&~hit)),
                            gain=float(np.dot(W[g],hit[g].astype(int)-ref[g])),
                            left_out=ba(hit,~g)-ba(ref,~g))
    rot=np.array([ba((tx(np.roll(yy[tr],k))>v)==b,np.ones(len(b),bool)) for k in range(1,sum(tr))])
    print(json.dumps(dict(n=len(b),ref=a0,transfer=qq,repairs=int(sum(hit&~ref)),harms=int(sum(ref&~hit)),
      briers=[float(np.mean((p-b)**2)) for p in (A,C)],months=months,placebo=[float(np.median(rot)),int(sum(rot>=qq-1e-14)),len(rot),float(max(rot))])))
if __name__=="__main__":main()

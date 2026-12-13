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
PAIRS=["BTCUSDT","ETHUSDT","ETHBTC"]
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
def main():
    root=Path(sys.argv[1])
    folders=[[root/"crossvenue02"],[root/"triangle864_sources",Path(sys.argv[2])],[root/"ethphase_sources"]]
    data=[]
    for f,s in zip(folders,PAIRS):
        t,p,_,rej=archive(f,s)
        assert len(rej)==4
        dates,y,_,_=native(t,p)
        k=np.searchsorted(t,dates)
        l=np.searchsorted(t,dates+DAY)
        assert np.array_equal(t[k],dates) and np.array_equal(t[l],dates+DAY)
        r=np.log(p[l]/p[k])*10000
        assert np.array_equal(y,r>0)
        data.append((dates,r))
    t=data[0][0]
    for v,_ in data[1:]:t=np.intersect1d(t,v)
    t=t[(t>=SPLIT)&(t+DAY<END)];assert len(t)==132
    x=[]
    for date,r in data:
        k=np.searchsorted(date,t);assert np.array_equal(date[k],t)
        x.append(r[k])
    b,e,d=x
    ratio=e-b
    d1=(e>0)!=(d>0); d2=(e>0)!=(ratio>0); dr=(ratio>0)!=(d>0)
    near=abs(ratio)<5
    assert sum(d1)==36 and np.array_equal(d1^d2,dr)
    q=np.quantile(abs(d-ratio),[.5,.95,1])
    print(json.dumps(dict(n=len(t),resid_abs=q.tolist(),native_numeraire=int(sum(d1)),conversion_numeraire=int(sum(d2)),
      reproduce=int(sum(d1&d2)),mismatch=int(sum(dr)),near=int(sum(near)),mismatch_near=int(sum(near&dr)))))
if __name__=="__main__":main()

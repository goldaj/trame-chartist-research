import os
for k in ("OPENBLAS_NUM_THREADS","OMP_NUM_THREADS","MKL_NUM_THREADS"):os.environ[k]="1"
import numpy as np
import sys,json,hashlib,xml.etree.ElementTree as ET
from pathlib import Path
from datetime import date
from decimal import Decimal
def read(root,fields,partial):
    out={};hashes={};counts={};seen=set();missing=[]
    for y in range(2003,2022):
        p=Path(root)/f"{y}.xml"
        if not p.exists(): raise FileNotFoundError(f"{y}.xml")
        raw=p.read_bytes();hashes[str(y)]=hashlib.sha256(raw).hexdigest()
        entries=[e for e in ET.fromstring(raw).iter() if e.tag.endswith("}entry")];n=len(entries)
        assert (200 if partial and y==2003 else 230)<=n<=260,(y,n)
        for e in entries:
            p=next(x for x in e.iter() if x.tag.endswith("}properties"));d={x.tag.split("}")[-1]:x.text for x in p};day=date.fromisoformat(d["NEW_DATE"][:10])
            assert day.year==y and day.weekday()<5 and day not in seen
            seen.add(day)
            if any(not d.get(k) for k in fields):
                assert not partial and day==date(2010,10,11),day
                missing.append(day.isoformat());continue
            v=tuple(Decimal(d[k])*100 for k in fields);assert all(x.is_finite() and x==int(x) for x in v)
            out[day]=tuple(map(int,v))
        counts[str(y)]=n
    return out,hashes,counts,missing

NH={"2003":"d3d8fd9a4b9b614d3e0d968ca87b6ac5e2718c1940a9eec9a4cb19034853f267","2004":"26b0ad61ea750b88ee74450da40b0b8d45d0b6de0e6242c5e85919360db01098","2005":"52a1cbef2e4ec0b54f46b6f8461d5c87ae0737f75d7c462f910bb43c2e671f74","2006":"2b4530870e63619215e70d917e84a1311f8f20f567cb8dd4e0d3a7fcdb0091f6","2007":"a3da2897d93a2cfd19fd7e03c52ab6be2ba933ceef3394a3bbcb09b0886e2927","2008":"818c3544acf711b9171a4f2a40650fc85f09fa5eaf2f5f1fcb890167d91481f0","2009":"116b63ea9631813e7c4622c070e625e990da6903cfb6b56804ee564a297521f1","2010":"8933d454837d0096c52ad4147ce767b5b828ec3c259118106939376da16ba43a","2011":"ce0031a25f633e5937b15e4a9e182987b7ec78c2bae850f1c7bde93340757593","2012":"b7b9edb38e0e9911b031ca9d4506d7604dbce6b56385dd4dc0c012196af07eab","2013":"85102bf3be66c1b7eb96a718e7ee5c7bb033f838c92052d4af10aa605578469f","2014":"61e61a0224de926642eceedfba541c91e3b8fbad8c13a3e9263948d9e9ab5ef3","2015":"ad46fbd9535e09927775e6cdfe6dc9e871fe911a21e5ba4549a272e9beec0f6b","2016":"a642d27190edc3300d129e7d438f89aaadb8e710b2f19f5a67d4f41be7af81f1","2017":"ab84933e840ff4772b1e34a8998f60dc69533533bc16cba4df3e3dbd6de1fbec","2018":"7a5d05e7425195784ffb6108f87bdcfe79fc6c54c38a0bd39890b5e17d03e062","2019":"526ee267e36f080d5519445b711a09683dcd01df2f71775424280d126cff0561","2020":"59444366e710574c87cce249192d24dcb688915df77533757d0786e6f3cc9736","2021":"879fb2f5bb2f0cee08971ba17fd2e98f304342c64622ce2ecad267a40ad430ef"}
RH={"2003":"5188fb17ea7e8367d6f6624bed7fc2c9a626ee59d7b57c0723066b714f3762f3","2004":"41e11abb0e9a659608f12e7e6f73b18e16c15076bd2fc11b7cc430037fab4c2d","2005":"1c8eb465605bdb79744215a07c7baeac3aeff90e143e1548d1c8b925f26aec52","2006":"87d00464dbacfba60fbcff5273a19929e75f9725fb91df3db0b09be82afd409d","2007":"c0ab01a5658822b4b290929d01a32009a9341b2bcee4980d29c4fa3dac34dbed","2008":"e6ed687e4ae4bcdd281448a0ad954c1f1a14964af67350a0d72cfe4cbff64ae3","2009":"121655404a062371138bacffe3ae6130d3e964b96021afe72e6b48eb82d88bed","2010":"51c246db3b0e3aa116be80278209e83d3be18c38794ad32016fa113560377e66","2011":"861b14be9c66aaa00952b912095d3c3c2a33a50d0c883f610adf15135bebf498","2012":"02a2e641555661904814126bcdb1526e3cb8f978927e7ccb8a8c658500f0af28","2013":"df848ea5300a3dc60a52807168200632c2d956d89f8d1a3d62367206b60dd131","2014":"b0f8294ba44b960432cc24f12dc3a4de5da641a7afc10f6aceb2ac6c7c85e344","2015":"64cf48685d41c5ebc8292862cb6b291f9da19bbe497ff13f878c61e4823194e1","2016":"88dc26cb5fe76e60ff2c53ab2b0f06621e5c0f079f1e4b3bbe8f205c7ba56a29","2017":"a4379b97527ec15e8ca7fb62c8939b066ab7956cd9afa07a6458a2fa9c433e2d","2018":"c96dd5b47d4c8accdcf907fee9c95a2073e04966aa299f5e60bfe278347a7fe3","2019":"c045aee15a751f513a44258d8894605a4b5358b865e0f46a2e34c35e51acc719","2020":"116ac7bd9d93fceaa6dd2a671d069a4c8d67e7f08e75966cebea12c4da253268","2021":"ced2a83af9ec7767e341628f857c45d30797662460b9ff614afe911c35451004"}
def k(row):return 5*row[1]-3*row[0]-2*row[2]
def sg(x):return 0 if x<0 else 1 if x==0 else 2
def keys(d,t,last):
    z=k(d[t]);delta=z-k(d[t-1]);s=d[t,2]-d[t,0];ds=s-(d[t-1,2]-d[t-1,0])
    return [last,3*last+sg(z),3*last+sg(delta),3*last+sg(s),3*last+sg(ds),9*last+3*sg(z)+sg(delta),3*last+sg(k(d[t-1]))]
def run(nroot,rroot):
    n,nh,nc,missing=read(nroot,["BC_5YEAR","BC_7YEAR","BC_10YEAR"],False)
    r,rh,rc,rm=read(rroot,["TC_5YEAR","TC_7YEAR","TC_10YEAR"],True)
    assert nh==NH and rh==RH and set(n)==set(r) and len(n)==4755
    ds=sorted(n);N=np.array([n[d] for d in ds]);R=np.array([r[d] for d in ds])
    for a in range(-10,11):
        for b in range(-10,11):assert k([a+5*b,a+7*b,a+10*b])==0
    q=np.array([[100,110,120],[103,112,123],[105,108,124],[108,115,126]])
    z=q.copy();z[3:]+=999;assert keys(q,2,1)==keys(z,2,1)
    assert k(q[2]+10)==k(q[2]) and k([10,14,20])==0 and k([10,15,20])==5
    cut=date(2021,12,6);valid=[t for t in range(2,len(ds)-1) if not ds[t-2]<cut<=ds[t+1]]
    yrs=np.array([ds[t+1].year for t in valid]);names=["LAST","LEVEL-K","DELTA-K","SLOPE","DELTA-SLOPE","BOTH-K","LAG-K"];sizes=[2,6,6,6,6,18,6];out=[]
    for yr,end in [(2015,2019),(2019,2022)]:
        tr=np.where(yrs<yr)[0];te=np.where((yrs>=yr)&(yrs<end))[0];assert tr[-1]<te[0]
        rng=np.random.default_rng(20261227+yr);ix=((rng.integers(0,len(te),size=(1000,int(np.ceil(len(te)/20))))[:,:,None]+np.arange(20))%len(te)).reshape(1000,-1)[:,:len(te)]
        for label,d in [("NOMINAL",N),("REAL",R)]:
            K=np.array([k(z) for z in d])
            for trg,series in [("10Y",d[:,2]),("K",K)]:
                features=np.array([keys(d,t,int(series[t]>series[t-1])) for t in valid]);yall=np.array([int(series[t+1]>series[t]) for t in valid]);y=yall[te];yt=yall[tr]
                pred=[]
                for j,sz in enumerate(sizes):
                    f=np.array([np.bincount(features[tr,j][yt==a],minlength=sz)+.5 for a in (0,1)]);f/=f.sum(axis=1,keepdims=True);pred.append(f[1,features[te,j]]>f[0,features[te,j]])
                def ba(ok):return float((ok[y==0].mean()+ok[y==1].mean())/2)
                yy=y[ix];results=[]
                for j,name in enumerate(names):
                    dlt=(pred[j]==y).astype(int)-(pred[0]==y).astype(int);b=dlt[ix];bt=((b*(yy==0)).sum(axis=1)/(yy==0).sum(axis=1)+(b*(yy==1)).sum(axis=1)/(yy==1).sum(axis=1))/2
                    results.append(dict(name=name,ba=ba(pred[j]==y),delta=ba(dlt),lower=float(np.sort(bt)[50]),flips=int((pred[j]!=pred[0]).sum()),repairs=int((dlt==1).sum()),harms=int((dlt==-1).sum())))
                out.append(dict(curve=label,target=trg,lo=yr,hi=end,train=len(tr),test=len(te),ties=sum(int(series[valid[i]+1]==series[valid[i]]) for i in te),kzero=sum(int(K[valid[i]]==0) for i in te),results=results))
    return dict(fixtures="PASS",matched_sessions=len(ds),excluded_method_boundary=len(ds)-3-len(valid),results=out)
if __name__=="__main__":print(json.dumps(run(*sys.argv[1:]),sort_keys=True,indent=2))

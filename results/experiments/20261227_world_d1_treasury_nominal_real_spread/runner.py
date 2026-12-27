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
def features(n,r,t):
    s=n-r;dN=n[t,1]-n[t-1,1];dR=r[t,1]-r[t-1,1];dS=s[t,1]-s[t-1,1]
    slope=s[t,1]-s[t,0];dslope=slope-(s[t-1,1]-s[t-1,0])
    b=int(dS>0);a=int(dN>0);c=int(dR>0);d=int(slope>0);e=int(dslope>0)
    return [b,4*b+2*a+c,4*b+2*d+e,16*b+8*a+4*c+2*d+e]
def ba(y,p):return float((np.mean(p[y==0]==0)+np.mean(p[y==1]==1))/2)
def run(nroot,rroot):
    n,nh,nc,missing=read(nroot,["BC_5YEAR","BC_10YEAR"],False)
    r,rh,rc,rm=read(rroot,["TC_5YEAR","TC_7YEAR","TC_10YEAR"],True)
    assert nh==NH and rh==RH and set(n)==set(r) and len(n)==4755
    ds=sorted(n);N=np.array([n[d] for d in ds]);R=np.array([[r[d][0],r[d][2]] for d in ds])
    x=np.array([[100,200],[105,199],[110,200],[105,203]])
    z=np.array([[50,100],[52,102],[50,99],[49,100]])
    assert features(x,z,2)[0]==int((200-99)>(199-102))
    q=x.copy();q[3:]+=1000;assert features(q,z,2)==features(x,z,2)
    cut=date(2021,12,6);f=[];target=[];dates=[];ties=[];excluded=0
    S=N-R
    for t in range(2,len(ds)-1):
        if ds[t-2]<cut<=ds[t+1]:excluded+=1;continue
        a=features(N,R,t);b=features(N,R,t-1);f.append(a+[b[3],b[0]]);target.append(int(S[t+1,1]>S[t,1]));ties.append(int(S[t+1,1]==S[t,1]));dates.append(ds[t+1])
    f=np.array(f);target=np.array(target);ties=np.array(ties);yrs=np.array([d.year for d in dates]);names=["LAST","COMPONENTS","SLOPE","JOINT","LAG","LAG-LAST"];out=[]
    for yr,end in [(2015,2019),(2019,2022)]:
        tr=yrs<yr;te=(yrs>=yr)&(yrs<end);tf=f[tr];ef=f[te];ty=target[tr];ey=target[te];prior=ty.mean();pred=[];repl=[]
        for j in range(6):
            mx=[2,8,8,32,32,2][j];n=np.bincount(tf[:,j],minlength=mx);k=np.bincount(tf[:,j],weights=ty,minlength=mx);base=5 if j in (4,5) else 0;ln=np.bincount(tf[:,base],minlength=2);lk=np.bincount(tf[:,base],weights=ty,minlength=2)
            a=ef[:,j];b=ef[:,base];p=np.where(n[a]>=20,(k[a]+1)/(n[a]+2),np.where(ln[b]>=20,(lk[b]+1)/(ln[b]+2),prior));pred.append((p>prior).astype(int));repl.append(int((n[a]<20).sum()))
        nte=len(ey);rng=np.random.default_rng(20261227);starts=rng.integers(0,nte,size=(1000,int(np.ceil(nte/20))));ix=((starts[:,:,None]+np.arange(20))%nte).reshape(1000,-1)[:,:nte];yb=ey[ix];n0=(yb==0).sum(axis=1);n1=(yb==1).sum(axis=1);assert min(n0)>0 and min(n1)>0
        res=[]
        for j,name in enumerate(names):
            p=pred[j];delta=(p==ey).astype(int)-(pred[0]==ey).astype(int);b=delta[ix];dsb=((b*(yb==0)).sum(axis=1)/n0+(b*(yb==1)).sum(axis=1)/n1)/2
            res.append({"name":name,"ba":ba(ey,p),"delta":ba(ey,p)-ba(ey,pred[0]),"lower":float(np.sort(dsb)[49]),"repairs":int((delta==1).sum()),"harms":int((delta==-1).sum()),"flips":int((p!=pred[0]).sum()),"fallback":repl[j]})
        out.append({"period":str(yr)+"–"+str(end-1),"train":int(tr.sum()),"test":int(te.sum()),"ties":int(ties[te].sum()),"results":res})
    return {"fixtures":"PASS","matched_sessions":len(ds),"excluded_method_boundary":excluded,"results":out}
if __name__=="__main__":print(json.dumps(run(*sys.argv[1:]),sort_keys=True,indent=2))

import os
for k in ("OPENBLAS_NUM_THREADS","OMP_NUM_THREADS","MKL_NUM_THREADS"):os.environ[k]="1"
import numpy as np
from datetime import date
from decimal import Decimal
import xml.etree.ElementTree as ET
import hashlib,json,sys
from pathlib import Path
EXPECTED={"2003":"5188fb17ea7e8367d6f6624bed7fc2c9a626ee59d7b57c0723066b714f3762f3","2004":"41e11abb0e9a659608f12e7e6f73b18e16c15076bd2fc11b7cc430037fab4c2d","2005":"1c8eb465605bdb79744215a07c7baeac3aeff90e143e1548d1c8b925f26aec52","2006":"87d00464dbacfba60fbcff5273a19929e75f9725fb91df3db0b09be82afd409d","2007":"c0ab01a5658822b4b290929d01a32009a9341b2bcee4980d29c4fa3dac34dbed","2008":"e6ed687e4ae4bcdd281448a0ad954c1f1a14964af67350a0d72cfe4cbff64ae3","2009":"121655404a062371138bacffe3ae6130d3e964b96021afe72e6b48eb82d88bed","2010":"51c246db3b0e3aa116be80278209e83d3be18c38794ad32016fa113560377e66","2011":"861b14be9c66aaa00952b912095d3c3c2a33a50d0c883f610adf15135bebf498","2012":"02a2e641555661904814126bcdb1526e3cb8f978927e7ccb8a8c658500f0af28","2013":"df848ea5300a3dc60a52807168200632c2d956d89f8d1a3d62367206b60dd131","2014":"b0f8294ba44b960432cc24f12dc3a4de5da641a7afc10f6aceb2ac6c7c85e344","2015":"64cf48685d41c5ebc8292862cb6b291f9da19bbe497ff13f878c61e4823194e1","2016":"88dc26cb5fe76e60ff2c53ab2b0f06621e5c0f079f1e4b3bbe8f205c7ba56a29","2017":"a4379b97527ec15e8ca7fb62c8939b066ab7956cd9afa07a6458a2fa9c433e2d","2018":"c96dd5b47d4c8accdcf907fee9c95a2073e04966aa299f5e60bfe278347a7fe3","2019":"c045aee15a751f513a44258d8894605a4b5358b865e0f46a2e34c35e51acc719","2020":"116ac7bd9d93fceaa6dd2a671d069a4c8d67e7f08e75966cebea12c4da253268","2021":"ced2a83af9ec7767e341628f857c45d30797662460b9ff614afe911c35451004"}
def read(root):
    dates=[];vals=[];hashes={};counts={}
    for y in range(2003,2022):
        raw=(Path(root)/f"{y}.xml").read_bytes()
        hashes[str(y)]=hashlib.sha256(raw).hexdigest();assert hashes[str(y)]==EXPECTED[str(y)]
        if y==2018:assert hashes[str(y)]=="c96dd5b47d4c8accdcf907fee9c95a2073e04966aa299f5e60bfe278347a7fe3"
        entries=[e for e in ET.fromstring(raw).iter() if e.tag.endswith("}entry")];n=len(entries)
        assert 200<n<=260 and (y==2003 or n>=230),(y,n)
        a=[]
        for e in entries:
            p=next(v for v in e.iter() if v.tag.endswith("}properties"));d={v.tag.split("}")[-1]:v.text for v in p};day=date.fromisoformat(d["NEW_DATE"][:10])
            assert day.year==y and day.weekday()<5,day
            a.append((day,tuple(d[k] for k in ("TC_5YEAR","TC_7YEAR","TC_10YEAR"))))
        a.sort();assert len({d for d,_ in a})==n
        for day,r in a:
            v=[Decimal(k)*100 for k in r];assert all(k.is_finite() and k==int(k) for k in v)
            dates.append(day);vals.append([int(k) for k in v])
        counts[str(y)]=n
    assert dates==sorted(set(dates))
    return dates,np.array(vals,dtype=int),hashes,counts
def feature(d,t):
    r=d[t]-d[t-1];last=int(r[2]>0);s=d[t,2]-d[t,0];sl=s-(d[t-1,2]-d[t-1,0]);slope=4*last+2*int(s>0)+int(sl>0);curve=2*slope+int((r[0]>0)==(r[1]>0));med=np.median(np.abs(np.diff(d[t-31:t,2])));level=4*last+2*int(d[t,2]>0)+int(abs(r[2])>=med)
    return [last,slope,curve,level]
def ba(y,p):return float(np.mean([np.mean(p[y==k]==k) for k in (0,1)]))
def run(root):
    dates,d,h,counts=read(root)
    f0=feature(d,40);q=d[:100].copy();q[41:]+=12345;assert feature(q,40)==f0
    f=[];target=[];ds=[];ties=[]
    for t in range(32,len(d)-1):
        a=feature(d,t);b=feature(d,t-1);f.append(a+[b[2],b[0]]);target.append(int(d[t+1,2]>d[t,2]));ds.append(dates[t+1]);ties.append(int(d[t+1,2]==d[t,2]))
    f=np.array(f);target=np.array(target);ties=np.array(ties);yrs=np.array([v.year for v in ds]);names=["LAST","SLOPE","CURVE","LEVEL","LAG","LAG-LAST"];out=[]
    for yr,end in [(2015,2019),(2019,2022)]:
        tr=yrs<yr;te=(yrs>=yr)&(yrs<end);assert not np.any(tr&te) and te.sum()>0
        tf=f[tr];ef=f[te];ty=target[tr];ey=target[te];prior=ty.mean();pred=[];repl=[]
        for j in range(6):
            n=np.bincount(tf[:,j],minlength=16);k=np.bincount(tf[:,j],weights=ty,minlength=16)
            base=5 if j in (4,5) else 0;ln=np.bincount(tf[:,base],minlength=2);lk=np.bincount(tf[:,base],weights=ty,minlength=2)
            a=ef[:,j];b=ef[:,base];p=np.where(n[a]>=20,(k[a]+1)/(n[a]+2),np.where(ln[b]>=20,(lk[b]+1)/(ln[b]+2),prior));pred.append((p>prior).astype(int));repl.append(int((n[a]<20).sum()))
        nte=len(ey);rng=np.random.default_rng(20261227);starts=rng.integers(0,nte,size=(1000,int(np.ceil(nte/20))));ix=((starts[:,:,None]+np.arange(20))%nte).reshape(1000,-1)[:,:nte];yb=ey[ix];n0=(yb==0).sum(axis=1);n1=(yb==1).sum(axis=1)
        res=[]
        for j,name in enumerate(names):
            p=pred[j];delta=(p==ey).astype(int)-(pred[0]==ey).astype(int);b=delta[ix];ds=((b*(yb==0)).sum(axis=1)/n0+(b*(yb==1)).sum(axis=1)/n1)/2
            res.append({"name":name,"ba":ba(ey,p),"delta":ba(ey,p)-ba(ey,pred[0]),"lower":float(np.sort(ds)[49]),"repairs":int((delta==1).sum()),"harms":int((delta==-1).sum()),"flips":int((p!=pred[0]).sum()),"changed_mass":float(np.mean([np.mean(p[ey==v]!=pred[0][ey==v]) for v in (0,1)])),"fallback":repl[j]})
        out.append({"period":str(yr)+"–"+str(end-1),"train":int(tr.sum()),"test":int(te.sum()),"ties":int(ties[te].sum()),"results":res})
    return {"fixtures":"PASS","total_sessions":len(dates),"source_hashes":h,"counts":counts,"results":out}
if __name__=="__main__":
    assert len(sys.argv)==2
    print(json.dumps(run(sys.argv[1]),sort_keys=True,indent=2))

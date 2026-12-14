"""Research only; minute files 2014–21 and frozen TWIN."""
import csv,gzip,hashlib,math,json,sys
from pathlib import Path
from datetime import datetime
import numpy as np
from sklearn.linear_model import LogisticRegression, HuberRegressor
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import roc_auc_score
from sklearn.isotonic import IsotonicRegression

data,ref=map(Path,sys.argv[1:])
sha=lambda f:hashlib.sha256(f.read_bytes()).hexdigest()
pins={"2014":"73050e76f337b5dcb6f9580cc02be81847198a2e34a22e94128cbe42ffcbf6e0","2015":"e5b3cc33ea278777052e7ca405eb7d937571df40dd48fe9fd2ae46e69699b8c3","2016":"c8cd9b559355101b5c7d17d55e6334c9c243c022efadb692356f4fb2693d7335","2017":"4c215e549bc5898ef52f299332baf65753384ffa19bd0163ec3b8a3eb3927c5e","2018":"5d545a64fe6358f7fad25c60086f91753318c8cff5c213f6dee929efc8eec822","2019":"0398e6c1e3989710b5354a32f1da76c6db47cc965e6c0d34a40578f799665e8c","2020":"cf00dea50649de3d314e5884b86a36a9744ad8272f0825db0aa7f13389b5c532","2021":"3e0a3d9f13ac913e0de20cc0d67e2104c434bb202e045a2638a59395928a2e70"}
assert sha(ref)=='2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383'
end=1640995200; cap=1483228800
hours={};past=0
for yr,h in pins.items():
    f=data/f"BTCUSD_bitstamp_1min_{yr}.csv.gz";assert sha(f)==h
    lo=int(datetime.fromisoformat(yr+"-01-01T00:00:00+00:00").timestamp())
    hi=int(datetime.fromisoformat(str(int(yr)+1)+"-01-01T00:00:00+00:00").timestamp())
    with gzip.open(f,"rt") as fp:
       for row in csv.DictReader(fp):
          at=int(datetime.fromisoformat(row["datetime_utc"]).timestamp())
          assert past<at and lo<=at<hi and at%60==0
          past=at
          if at+60>=end: continue
          closing=(at//3600+1)*3600
          m,p,ok=hours.get(closing,(0,None,True))
          hours[closing]=(m+1,math.log(float(row["close"])) if (at+60)%3600==0 else p,ok and (at%3600)//60==m)
def price(t):
    m,p,g=hours.get(t,(0,None,False))
    return p if m==60 and g else None
def input_at(o):
    p=[price(j) for j in range(o-86400,o,3600)]
    if None in p:return None
    r=np.diff(p); v=[]
    for a in np.split(r,[7,15]):
       sd=math.sqrt(a@a);v.extend([a.sum()/sd if sd else 0,np.mean(a>0)])
    return v+[math.log(max(math.sqrt(r@r),1e-12))]
def actual(o,t):
    x,z=price(o),price(t)
    return math.expm1(z-x) if x is not None and z is not None else None
cut=1451606400
F=[];FY=[];C=[];CY=[];bad=[0,0]
for o in range(1388534400,cap-2*86400,86400):
    if o+86400==cut:continue
    x=input_at(o);lab=actual(o,o+86400)
    fit=o+86400<cut
    if x is None or lab is None:bad[int(not fit)]+=1;continue
    if fit:F.append(x);FY.append(lab)
    elif o>=cut:C.append(x);CY.append(lab)
r=np.load(ref);tt=r["t"];assert (tt<end).all() and (tt%86400==0).all() and (tt>=cap).all()
y=r["y"];twin=r["additive"]>r["prior"]; ix=[]; P=[]
for i,t in enumerate(tt):
    x=input_at(int(t)-86400)
    if x is not None:ix.append(i);P.append(x)
ix=np.array(ix,int); Y=y[ix];Q=twin[ix];P=np.asarray(P);C=np.asarray(C)
sc=StandardScaler().fit(F);Xt=sc.transform(F); Z=sc.transform(P); K=sc.transform(C)
f0=np.array(FY)
amp=LogisticRegression(C=1,tol=1e-8,max_iter=500).fit(Xt,abs(f0)>=.01)
direc=LogisticRegression(C=1,tol=1e-8,max_iter=500).fit(Xt,f0>0)
m=abs(f0)>=.01
small=LogisticRegression(C=1,tol=1e-8,max_iter=500).fit(Xt[~m],f0[~m]>0)
big=LogisticRegression(C=1,tol=1e-8,max_iter=500).fit(Xt[m],f0[m]>0)
pw=small.predict_proba(Z)[:,1];ps=big.predict_proba(Z)[:,1]
q=amp.predict_proba(Z)[:,1]; qc=amp.predict_proba(K)[:,1]
iso=IsotonicRegression(out_of_bounds='clip').fit(qc,abs(np.array(CY))>=.01)
qa=iso.predict(q);pbase=direc.predict_proba(Z)[:,1];const=float(m.mean())
ret=np.array([actual(int(tt[i])-86400,int(tt[i])) for i in ix]);assert np.isfinite(ret).all()
strong=abs(ret)>=.01
def ba(p,q):
    return float((np.mean(p[q]==True)+np.mean(p[~q]==False))/2) if q.any() and (~q).any() else None
ans=dict(n=len(ix),train=len(F),train_strong=int(m.sum()),cal=len(C),missing=bad,twin=ba(Q,Y),heads_disagree=int(((pw>.5)!=(ps>.5)).sum()),
    amplitude_auc=float(roc_auc_score(strong,q)), amplitude_brier=[float(np.mean((k-strong)**2)) for k in (q,qa)],arms={})
for name,p in (("general",pbase),("small",pw),("big",ps),("fixed_mix",(1-const)*pw+const*ps),("mix_raw",(1-q)*pw+q*ps),
             ("mix_cal",(1-qa)*pw+qa*ps),("oracle_by_amplitude",np.where(strong,ps,pw))):
    pred=p>.5
    rep=(pred==Y)&(Q!=Y);dm=(pred!=Y)&(Q==Y)
    G=twin.copy();G[ix]=pred
    ans["arms"][name]=dict(rep=int(rep.sum()),harm=int(dm.sum()),ba=ba(pred,Y),global_ba=ba(G,y),brier=float(np.mean((p-Y)**2)))
print(json.dumps(ans))

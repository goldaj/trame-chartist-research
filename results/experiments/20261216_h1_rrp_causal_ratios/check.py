from pathlib import Path
from hashlib import sha1
import sys,json
parent=Path(sys.argv.pop(1)).read_bytes()
assert sha1(f"blob {len(parent)}\0".encode()+parent).hexdigest()=="e7f10f315261c42d0c0324501eac38d6bacb5002"
src=parent.decode()
src=src.replace("ii=np.flatnonzero(eligible&(t>t0-30*D)&(t<=t0))","lo=t.searchsorted(t0-30*D,side='right'); hi=t.searchsorted(t0,side='right')\n  ii=lo+np.flatnonzero(eligible[lo:hi])")
rrp_path=Path(sys.argv.pop(2))
src=src.replace('f,av=minute_hours(t,Path("input"))','f,av=rrp_features(t,h)')
assert 'f,av=rrp_features(t,h)' in src
src=src[:src.index(" n=lambda col:")]+''' codes={k:3*side+f[:,i] for i,k in enumerate(("rrp","late","age"))}
 pred={"cut":p}
 for k,raw in codes.items():pred[k]=replay(t,h,p,side,raw,y-p,elig,avail,test,"online")
 out={}
 for year in (2020,2021):
  sel=(t>=ep(f"{year}-01-01"))&(t<ep(f"{year+1}-01-01"))
  table={}
  for k0,sel0 in (("all",sel),("common",sel&avail)):
   yy=y[sel0];hh=thr[sel0]; ref=p[sel0]>hh;good0=ref==yy
   months=t[sel0].astype("datetime64[s]").astype("datetime64[M]")
   M=np.array([months==k for k in np.unique(months)],int)
   I=np.random.default_rng(20261216).integers(len(M),size=(4000,len(M)));dd=lambda z:z[I].sum(1)
   scores={}
   for k,q in pred.items():
    pp=q[sel0]; d=pp>hh;good=d==yy;delta=good.astype(int)-good0.astype(int);ch=d!=ref
    bs=50*(dd(M@(delta*yy))/dd(M@yy)+dd(M@(delta*~yy))/dd(M@~yy))
    scores[k]=dict(ba=float(50*(good[yy].mean()+good[~yy].mean())),brier=float(((pp-yy)**2).mean()),repair=int((ch&good).sum()),harm=int((ch&~good).sum()),ci=np.quantile(bs,[.025,.975]).tolist())
   table[k0]=dict(n=int(sel0.sum()),metrics=scores)
  out[year]=dict(counts={k:np.bincount(f[sel&avail,i],minlength=3).tolist() for i,k in enumerate(codes)},reports=int(len(np.unique(f[sel&avail,3]))),table=table)
 print(json.dumps({"train_n":int(initial.sum()),"years":out},indent=2))
if __name__=="__main__":main()
'''
import numpy as np
from hashlib import sha256
raw=rrp_path.read_bytes()
assert sha256(raw).hexdigest()=="ee67327bb7197773637a3c324748854722ef7f03377febc7738e06cd7d51aaa1"
rows=sorted((z for z in json.loads(raw)["repo"]["operations"] if (z["operationType"],z["term"],z["auctionStatus"],z["closeTime"])==("Reverse Repo","Overnight","Results","13:15") and any(x["securityType"]=="Treasury" for x in z["details"])),key=lambda z:z["operationDate"])
dt=np.array([r["operationDate"] for r in rows],dtype="datetime64[D]")
assert len(np.unique(dt))==len(dt)==751
val=np.array([r["totalAmtAccepted"]/1e9 for r in rows])
bad=np.array([r["lastUpdated"][:10]!=r["operationDate"] for r in rows])
assert bad.sum()==6
def rrp_features(t,h):
 orig=(t-h).astype("datetime64[s]").astype("datetime64[D]")
 i=np.searchsorted(dt+1,orig,side="right")-1
 j=np.maximum(i,10)
 age=(orig-dt[j]).astype(int)
 safe=(dt[j].astype("datetime64[M]")==dt[j-10].astype("datetime64[M]"))
 br=(dt[j-10]<np.datetime64("2021-06-17"))&(dt[j]>=np.datetime64("2021-06-17"))
 history=bad[j[:,None]-np.arange(11)].any(1)
 ok=(i>=10)&(age>=1)&(age<=5)&safe&~br&~history
 assert (dt[j[ok]]+1<=orig[ok]).all()
 def shape(q):
  diff=val[q]-val[q-5]
  size=np.abs(diff)
  return 1+np.sign(diff).astype(int)*((size>1)&(size/np.maximum(val[q-5],1)>.10))
 return np.c_[shape(j),shape(j-5),np.clip(age-1,0,2),j],ok
exec(compile(src,"<pinned_H1_parent>","exec"),{"__name__":"__main__","rrp_features":rrp_features})

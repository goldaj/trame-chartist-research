import sys,json
import numpy as np
from pathlib import Path
from hashlib import sha1
file0,model,loader=sys.argv[1:]
b=Path(file0).read_bytes()
assert sha1(f"blob {len(b)}\0".encode()+b).hexdigest()=="71730752dfe5296574fcc1283f95433ae4df5762"
s=b.decode().replace(" out={}"," capture(t,y,thr,test,avail,pred)\n return\n out={}",1)
s=s.replace('"hour_features":hour_features}', '"hour_features":hour_features,"capture":capture}')
out0=[]
def capture(*v):out0.append(v)
sys.argv=[file0,model,loader]
exec(compile(s,file0,"exec"),{"__name__":"__main__","capture":capture})
assert len(out0)==1
t,y,th,test,avail,P=out0[0]
assert np.all(t%86400==0)
out={}
for yr,ref_ba,ver_ba in [(2020,56.651888090506034,54.373948937471326),(2021,55.69759057862165,54.4658414949228)]:
 sel=test&avail&(t.astype("datetime64[s]").astype("datetime64[Y]")==np.datetime64(str(yr),"Y"))
 yy=y[sel]; th0=th[sel]; ref=P["twin"][sel]>th0
 error=ref!=yy
 sw={key:(P[key][sel]>th0)!=ref for key in ("verdict","direction","old")}
 V,D,O=(sw[k] for k in ("verdict","direction","old"))
 assert abs(50*((~error)[yy].mean()+(~error)[~yy].mean())-ref_ba)<1e-10
 g=(ref^V)==yy
 assert abs(50*(g[yy].mean()+g[~yy].mean())-ver_ba)<1e-10
 already=D|O
 detail={str(i):int((error&((4*V.astype(int)+2*D.astype(int)+O.astype(int))==i)).sum()) for i in range(8)}
 month=(t[sel].astype("datetime64[s]").astype("datetime64[M]").astype(int)%12)
 strata=4*month+2*ref.astype(int)+already.astype(int)
 E=error&~already
 weight=np.where(yy,50./yy.sum(),50./(~yy).sum())*E
 observed=(V*weight).sum()
 rng=np.random.default_rng(20261216)
 W=np.zeros(4000);N=np.zeros(4000,int);fixed=0
 for b in np.unique(strata):
  j=np.flatnonzero(strata==b); n=V[j].sum()
  if n==0 or n==len(j):
   fixed+=1
   if n:W+=weight[j].sum();N+=E[j].sum()
   continue
  for i in range(4000):
   k=rng.choice(j,n,replace=False)
   W[i]+=weight[k].sum();N[i]+=E[k].sum()
 oracle0=ref_ba+float((weight*0+np.where(yy,50./yy.sum(),50./(~yy).sum())*error*already).sum())
 out[yr]=dict(n=int(sel.sum()),detail=detail,unique=int((V&E).sum()),base_oracle=float(oracle0),new_oracle=float(oracle0+observed),
  null_ge=float(np.mean(W>=observed-1e-12)),null_ci=np.quantile(W,[.025,.5,.975]).tolist(),count_ci=np.quantile(N,[.025,.5,.975]).tolist(),
  total_strata=int(len(np.unique(strata))),fixed_strata=fixed)
print(json.dumps(out,indent=2))

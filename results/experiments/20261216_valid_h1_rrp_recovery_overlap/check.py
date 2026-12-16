import sys,json
import numpy as np
from pathlib import Path
from hashlib import sha1
file0,file1,model,loader,rrp=sys.argv[1:]
def run(file,sha,macro):
 raw=Path(file).read_bytes()
 assert sha1(f"blob {len(raw)}\0".encode()+raw).hexdigest()==sha
 s=raw.decode().replace(" out={}"," capture(t,y,thr,test,avail,pred,f)\n return\n out={}",1)
 got=[]
 def capture(*v):got.append(v)
 k="rrp_features" if macro else "responses"
 s=s.replace(f'"{k}":{k}}}',f'"{k}":{k},"capture":capture}}')
 sys.argv=[file,model,loader]+([rrp] if macro else [])
 exec(compile(s,file,"exec"),{"__name__":"__main__","capture":capture})
 assert len(got)==1
 return got[0]
t,y,h,test,a,A,_=run(file0,"eb6733787e8164808bbdfa8a0364ad5d81c9d146",False)
u,Y,H,z,b,B,f=run(file1,"b79d508abf774228c465c4f649d1e5a18325f6bf",True)
for x,w in [(t,u),(y,Y),(h,H),(test,z),(A["cut"],B["cut"])]:np.testing.assert_equal(x,w)
out={}
for yr,expected in [(2020,55.68527824124927),(2021,52.79837644400207)]:
 same=(t.astype("datetime64[s]").astype("datetime64[Y]")==np.datetime64(str(yr),"Y"))&test&b
 yy=y[same]
 assert abs(50*(((B["rrp"][same]>h[same])==yy)[yy].mean()+(((B["rrp"][same]>h[same])==yy)[~yy].mean()))-expected)<1e-10
 use=same&a
 yy=y[use];ref=A["cut"][use]>h[use]
 err=ref!=yy
 sw=(A["recovery"][use]>h[use])!=ref
 event=f[use,3]
 grp=4*event+2*ref.astype(int)+sw.astype(int)
 E=err&~sw
 w0=np.where(yy,50/yy.sum(),50/(~yy).sum())
 oracle=(w0*(~err|sw)).sum()
 rng=np.random.default_rng(20261216)
 table={}
 for key in ("rrp","late","age"):
  change=(B[key][use]>h[use])!=ref
  obs=(change*w0*E).sum()
  W=np.zeros(4000); total=0; fixed=0
  for c in np.unique(grp):
   g=np.flatnonzero(grp==c);n=int(change[g].sum());K=int(E[g].sum())
   total+=1
   if n==0 or n==len(g) or K in (0,len(g)):fixed+=1
   if K:
    weights=w0[g][E[g]]
    assert np.all(weights==weights[0])
    W+=rng.hypergeometric(K,len(g)-K,n,4000)*weights[0]
  table[key]=dict(unique=int((change&E).sum()),shared=int((change&sw&err).sum()),upper=float(oracle+obs),null_ge=float(np.mean(W>=obs-1e-12)),median_null=float(np.median(W)),observed_gain=float(obs),strata=total,count_strata_deterministic=fixed)
 out[yr]=dict(hours=int(use.sum()),events=int(len(np.unique(event))),oracle_before=float(oracle),table=table)
print(json.dumps(out,indent=2))

from pathlib import Path
from hashlib import sha1
import json,sys,numpy as np
x,y,z,parent,loader=sys.argv[1:]
def run(file,sha):
 a=Path(file).read_bytes()
 assert sha1(f"blob {len(a)}\0".encode()+a).hexdigest()==sha
 s=a.decode()
 assert s.count(" out={}")==1
 s=s.replace(" out={}"," capture(t,y,thr,test,avail,pred)\n return\n out={}")
 s=s.replace('"responses":responses}', '"responses":responses,"capture":capture}')
 got=[]
 def capture(t,y,h,test,avail,p):
  got.append((t,y,h,test,avail,p))
 sys.argv=[file,parent,loader]
 exec(compile(s,file,"exec"),{"__name__":"__main__","capture":capture})
 assert len(got)==1
 return got[0]
p=run(x,"e9b277378da3837cd9528346afd09453f8e41dd5")
q=run(y,"85444767ad6ed56b616bfae711fc550b47e09a30")
r=run(z,"2b6f2ce3bb816a5cff1f7fec0de1146d015f5bb9")
for e in (q,r):
 for a,b in zip(p[:5],e[:5]):np.testing.assert_array_equal(a,b)
 np.testing.assert_array_equal(p[-1]["cut"],e[-1]["cut"])
t,y,th,test,av,P=p
Q,R=q[-1],r[-1]
def ep(s):return int(np.datetime64(s,"s").astype("int64"))
out={}
keys=("crossing","chiral","phase")
for year in (2020,2021):
 sel=test&av&(t>=ep(f"{year}-01-01"))&(t<ep(f"{year+1}-01-01"))
 yy=y[sel];h=th[sel];base=P["cut"][sel]>h
 real=np.stack([base,P["last_crossing"][sel]>h,Q["oriented"][sel]>h,R["joint"][sel]>h])
 wit=np.stack([base,P["rotated_order"][sel]>h,Q["mirror_local"][sel]>h,R["phase_witness"][sel]>h])
 g=base==yy
 def ba(x):return float(50*(x[yy].mean()+x[~yy].mean()))
 f=(real[1:]!=base).T
 ff=f.sum(1)
 native=np.array([ba(g|(ff>0)),ba(np.logical_xor(g,ff>=3))])
 months=t[sel].astype("datetime64[s]").astype("datetime64[M]")
 strata=[np.flatnonzero((months==m)&(base==k)) for m in np.unique(months) for k in (0,1)]
 assert sum(i.size for i in strata)==len(yy) and min(i.size for i in strata)>1
 expected_count=0;var_count=0;expected_gain=0
 for i in strata:
  n=len(i);m=(~g[i]).sum();k=np.count_nonzero(ff[i]);p=m/n
  expected_count+=k*p;var_count+=k*p*(1-p)*(n-k)/(n-1)
  weight=50/np.count_nonzero(yy!=base[i[0]])
  expected_gain+=k*p*weight
 rng=np.random.default_rng(20261216)
 draws=[];counts=[];z=ff.copy()
 for b in range(512):
  for i in strata:z[i]=ff[rng.permutation(i)]
  draws.append([ba(g|(z>0)),ba(np.logical_xor(g,z>=3))])
  counts.append(np.count_nonzero((~g)&(z>0)))
 a=np.array(draws); count=np.array(counts)
 out[year]=dict(n=len(yy),base=ba(g),native=native.tolist(),expected_oracle=ba(g)+expected_gain,expected_repairs=expected_count,sd_repairs=float(np.sqrt(var_count)),observed_repairs=int(((~g)&(ff>0)).sum()),sim_repairs=float(count.mean()),quantiles=np.quantile(a,[.025,.5,.975],axis=0).tolist(),at_least=[int((a[:,i]>=native[i]-1e-12).sum()) for i in range(2)])
print(json.dumps(out,indent=2))

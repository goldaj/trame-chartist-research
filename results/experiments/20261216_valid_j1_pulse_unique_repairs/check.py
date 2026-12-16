import sys,json,numpy as np
from pathlib import Path
from hashlib import sha1
def run(file,sha,stop,argv):
 p=Path(file).read_bytes()
 assert sha1(f"blob {len(p)}\0".encode()+p).hexdigest()==sha
 s=p.decode();assert stop in s
 sys.argv=[file]+argv
 ns={"__name__":"__frozen__"};exec(compile(s[:s.index(stop)],file,"exec"),ns);return ns
vote,pulse,pressure,v,p,loader=sys.argv[1:]
x=run(vote,"199443287ddc24310c81c3e8da8dd3a26a36fe6d","assert np.all(t%86400==0)",[pressure,v,p,loader])
e=run(pulse,"168dffeb37551acd1fc7dd1697fa2a7dcea44e55","out={}\nfor yr",[loader])
for k in ("t","y","test"):np.testing.assert_equal(x[k],e[k])
np.testing.assert_equal(x["th"],e["thr"])
np.testing.assert_equal(x["base"],e["p"])
t=x["t"];truth=x["y"];ref=x["ref"];old=x["changed"]
assert np.all(t%86400==0)
rng=np.random.default_rng(20261216)
out={}
for yr in (2020,2021):
 sel=x["test"]&x["av"]&e["ready"]&(t.astype("datetime64[s]").astype("datetime64[Y]")==np.datetime64(str(yr),"Y"))
 assert int(sel.sum())=={2020:366,2021:365}[yr]
 yy=truth[sel];r=ref[sel];q=old[sel];correct=r==yy;original=(~correct)&q
 w=np.where(yy,50./yy.sum(),50./(~yy).sum())
 avail=(~correct)&(~q)
 months=t[sel].astype("datetime64[s]").astype("datetime64[M]").astype(int)
 groups=months*4+2*r+q.astype(int)
 cells=[np.flatnonzero(groups==g) for g in np.unique(groups)]
 R={}
 for k in ("ordered","unordered","center","rotate"):
  fl=((e["arms"][k+"_expand"][sel]>e["thr"][sel])!=r)
  good=fl&~correct
  j=good&~original
  gain=float(w@j)
  sim=np.zeros(4000)
  counts=np.zeros(4000,int)
  for ids in cells:
   K=int(fl[ids].sum())
   if not K:continue
   z=rng.random((4000,len(ids))).argsort(1)[:,:K];sids=ids[z]
   sim+=((w*avail)[sids]).sum(1)
   counts+=avail[sids].sum(1)
  R[k]=dict(changed=int(fl.sum()),new_repairs=int(j.sum()),overlap=int((good&original).sum()),harms=int((fl&correct).sum()),gain=gain,oracle=float(w@(correct|original|j)),witness_pct=float(100*(sim>=gain-1e-10).mean()),witness_repairs_median=float(np.median(counts)))
 out[yr]=dict(n=int(sel.sum()),base=float(w@correct),oracle_before=float(w@(correct|original)),core_repairs=int(original.sum()),rows=R)
print(json.dumps(out,indent=2))

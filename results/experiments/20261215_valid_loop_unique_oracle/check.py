from pathlib import Path
from hashlib import sha1
import numpy as np
import sys,json
def raw(p,pin):
 r=Path(p).read_bytes()
 assert sha1(f"blob {len(r)}\0".encode()+r).hexdigest()==pin
 return r.decode('utf-8')
def inspect(ts,y,q,th,seen,tr,pred,s):
 out={}
 Q=pred["cut"] if "cut" in pred else pred["twin"]
 assert np.array_equal(Q,q)
 T=np.quantile(np.abs(q[tr]-th[tr]),[.25,.5,.75])
 band=np.searchsorted(T,np.abs(q-th),side="right")
 for s0,s1 in (("2021-01-01","2021-07-01"),("2021-07-01","2022-01-01")):
  m=(ts>=s(s0))&(ts<s(s1))
  yy=y[m];bb=q[m]>th[m];ss=seen[m];bad=bb!=yy
  D={k:(p[m]>th[m])!=bb for k,p in pred.items() if k not in ("cut","twin")}
  assert all(0<v.sum()<len(m[m]) and np.all(~v|ss) for v in D.values())
  assert all(not np.array_equal(D["first"],D[k]) for k in ("terminal","lagged","sum"))
  vv=D["terminal"]|D["lagged"]|D["sum"]
  new=D["first"]&~vv; w=np.where(yy,50./yy.sum(),50./(~yy).sum())
  add=float(w[new&bad].sum())
  months=ts[m].astype("datetime64[s]").astype("datetime64[M]")
  rng=np.random.default_rng(20261215);null=np.zeros(4096)
  mb=band[m]
  for month in np.unique(months):
   for j in range(4):
    for side in (0,1):
     c=ss&(~vv)&(months==month)&(mb==j)&(bb==side)
     e=(bad&c).sum(); n=c.sum();x=(new&c).sum()
     if x:
      null+=rng.hypergeometric(e,n-e,x,size=len(null))*(50/(~yy).sum() if side else 50/yy.sum())
  tail=(1+(null>=add-1e-10).sum())/(1+len(null))
  out[s0]=dict(n=int(m.sum()),common=int(ss.sum()),candidate_flips=int(D["first"].sum()),candidate_unique_flips=int(new.sum()),unique_repairs=int((new&bad).sum()),
   oracle_witness_pct=float(w[(~bad)|vv].sum()),oracle_all_pct=float(w[(~bad)|vv|D["first"]].sum()),candidate_gain_pp=add,placebo_p95_pp=float(np.quantile(null,.95)),placebo_tail=float(tail),adjusted_tail=float(min(1,4*tail)))
 return out
def main():
 h1=raw(orig[1],"fa18deb89eb51bde3da36e481727f32dee2b19a1")
 d1=raw(orig[2],"43b96995ac4dd93a717b97aaab0f3ac3822e4b77")
 assert 'np.arange(48,0,-1)' in d1 and 'steps-48*H' in d1
 for horizon in ('H1','D1'):
  c=h1
  if horizon=="D1":
   for a,b in (
    ("exotic54/private_predictions.npz","daily39/private_predictions.npz"),
    ('B["PINS"]["H1"]','B["PINS"]["D1"]'),
    ('("t","y","cut","prior")','("t","y","additive","prior")'),
    ("origin=ts-H","origin=ts-24*H\n assert np.all(ts%(24*H)==0) and np.all(np.diff(ts)==24*H)"),
    ("np.arange(12,0,-1)","np.arange(48,0,-1)"),
    ("steps-24*H","steps-48*H"),
    ('"cut"','"twin"')
   ):
    assert c.count(a)>0
    c=c.replace(a,b)
  assert c.count(" re={}")==1
  c=c.replace(" re={}"," return inspect(ts,y,q,th,seen,tr,pred,s)\n re={}")
  o={"__name__":"__frozen__","inspect":inspect}
  exec(compile(c,"<pinned_loop_parents>","exec"),o)
  z=o["main"]()
  RESULTS[horizon]=z
RESULTS={}
if __name__=="__main__":
 orig=sys.argv[:];sys.argv=[orig[0]]+orig[3:];main();print(json.dumps(RESULTS,indent=2))

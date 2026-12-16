import sys,json,numpy as np
from pathlib import Path
from hashlib import sha1
def run(file,sha,stop,argv):
 p=Path(file).read_bytes()
 assert sha1(f"blob {len(p)}\0".encode()+p).hexdigest()==sha
 s=p.decode();assert stop in s
 sys.argv=[file]+argv
 ns={"__name__":"__frozen__"};exec(compile(s[:s.index(stop)],file,"exec"),ns);return ns
vote,pulse,pressure,v,p,loader,modalfile=sys.argv[1:]
x=run(vote,"199443287ddc24310c81c3e8da8dd3a26a36fe6d","assert np.all(t%86400==0)",[pressure,v,p,loader])
e=run(pulse,"168dffeb37551acd1fc7dd1697fa2a7dcea44e55","out={}\nfor yr",[loader])
for k in ("t","y","test"):np.testing.assert_equal(x[k],e[k])
np.testing.assert_equal(x["th"],e["thr"])
np.testing.assert_equal(x["base"],e["p"])
t=x["t"];truth=x["y"];ref=x["ref"];old=x["changed"]
assert np.all(t%86400==0)
rng=np.random.default_rng(20261216)
m=run(modalfile,"394567adfadad65f252ac856864e1dcf2f8ab36e","out={}\nfor yr",[loader])
for k in ("t","y","test","ref"):np.testing.assert_equal(x[k],m[k])
np.testing.assert_equal(x["th"],m["thr"])
np.testing.assert_equal(x["base"],m["p"])
md=((m["run"]//3)!=ref)
out={}
for yr in (2020,2021):
 sel=x["test"]&x["av"]&e["ready"]&(t.astype("datetime64[s]").astype("datetime64[Y]")==np.datetime64(str(yr),"Y"))
 assert int(sel.sum())=={2020:366,2021:365}[yr]
 yy=truth[sel];r=ref[sel];q=old[sel];m0=md[sel];correct=r==yy
 w=np.where(yy,50./yy.sum(),50./(~yy).sum())
 pool=(q|m0)&~correct
 left=w*(~correct)*(~pool)
 f=lambda k:(e["arms"][k+"_expand"][sel]>e["thr"][sel])!=r
 U=f("ordered");V=f("rotate")
 months=t[sel].astype("datetime64[s]").astype("datetime64[M]").astype(int)
 groups=months*8+4*r+2*q+m0
 cells=[np.flatnonzero(groups==g) for g in np.unique(groups)]
 sim=np.zeros(4000)
 for ids in cells:
  K=int((U|V)[ids].sum())
  if not K:continue
  j=rng.random((4000,len(ids))).argsort(1)[:,:K]
  sim+=left[ids[j]].sum(1)
 g00=(~correct)&~q;g0=(~correct)&~pool
 auc=float(w@(correct|pool))
 stats=lambda z,avail:dict(new_repairs=int((z&avail).sum()),points=float(w@(z&avail)))
 out[yr]=dict(n=int(sel.sum()),core=int(((~correct)&q).sum()),with_modal=int(pool.sum()),oracle_modal=auc,
      ordered=stats(U,g0),rotated=stats(V,g0),overlap=int((U&V&g0).sum()),union=stats(U|V,g0),before_modal_union=stats(U|V,g00),expanded_oracle=auc+float(left@(U|V)),
      matched_vect_pct=float(100*(sim>=float(left@(U|V))-1e-10).mean()))
print(json.dumps(out,indent=2))

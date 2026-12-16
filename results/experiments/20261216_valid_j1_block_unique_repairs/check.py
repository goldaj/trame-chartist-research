import sys,json,numpy as np
from pathlib import Path
from hashlib import sha1
def run(file,sha,stop,loader):
 b=Path(file).read_bytes()
 assert sha1(f"blob {len(b)}\0".encode()+b).hexdigest()==sha
 s=b.decode();assert stop in s
 sys.argv=[file,loader];ns={"__name__":"__frozen__"}
 exec(compile(s[:s.index(stop)],file,"exec"),ns);return ns
p,q,l=sys.argv[1:]
x=run(p,"23569923112a6e65c3838b6f3e5511f5eed10321","out={}\nfor yr",l)
m=run(q,"47dee762dc24f7d7f52e0f6747f410b007a0b10f","margin=np.abs",l)
for k in ["t","p","thr","y","test","valid"]: np.testing.assert_equal(x[k],m[k])
t=x["t"];y=x["y"];ref=x["p"]>x["thr"];modal=m["run"]//3
assert np.all(t%86400==0)
rng=np.random.default_rng(20261216)
results={}
for year in ("2020","2021"):
 sel=x["test"]&x["ready"]&(t.astype("datetime64[s]").astype("datetime64[Y]")==np.datetime64(year))
 yy=y[sel]; rr=ref[sel]; anchor=rr==yy; mo=modal[sel]!=rr
 wt=np.where(yy,50./yy.sum(),50./(~yy).sum())
 base=float(wt@anchor)
 oracle=float(wt@(anchor|mo))
 hard=~anchor&~mo
 strata=t[sel].astype("datetime64[s]").astype("datetime64[M]").astype(int)*4+2*rr+mo
 cells=[np.flatnonzero(strata==i) for i in np.unique(strata)]
 arms={}
 for k,u in x["arms"].items():
  if k=="twin":continue
  differs=(u[sel]>x["thr"][sel])!=rr
  repairs=differs&~anchor
  new=differs&hard
  gain=float(wt@new)
  null=np.zeros(4000)
  for ids in cells:
   n=int(differs[ids].sum())
   if not n:continue
   ids=ids[rng.random((4000,len(ids))).argsort(1)[:,:n]]
   null+=(wt*hard)[ids].sum(1)
  arms[k]=dict(activated=int(differs.sum()),repairs=int(repairs.sum()),overlap=int((repairs&mo).sum()),
   new=int(new.sum()),harms=int((differs&anchor).sum()),oracle=oracle+gain,
   gain=gain,null_ge_pct=float(100*(null>=gain-1e-10).mean()))
 results[year]=dict(n=int(sel.sum()),base=base,modal_oracle=oracle,modal_repair=int((mo&~anchor).sum()),arms=arms)
print(json.dumps(results,indent=2))

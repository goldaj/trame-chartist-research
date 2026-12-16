from pathlib import Path
from hashlib import sha1
import json,numpy as np,sys
def run(file,sha,stop,argv):
 b=Path(file).read_bytes()
 assert sha1(f"blob {len(b)}\0".encode()+b).hexdigest()==sha
 s=b.decode();assert stop in s
 sys.argv=[file]+argv;ns={"__name__":"__frozen__"};exec(compile(s[:s.index(stop)],file,"exec"),ns);return ns
p,q,l,a=sys.argv[1:]
x=run(p,"c8b1936ea1069acb06e95e4a78cf2e4bd4efc850","r=y.astype",[l,a])
m=run(q,"47dee762dc24f7d7f52e0f6747f410b007a0b10f","margin=np.abs",[l])
for k in ["t","p","thr","y","test","valid"]: np.testing.assert_equal(x[k],m[k])
t=x["t"];y=x["y"];ref=x["p"]>x["thr"];modal=m["run"]//3;h=86400
assert np.all(t%h==0)
rng=np.random.default_rng(20261216)
results={}
for year in ("2020","2021"):
 sel=x["test"]&x["ready"]&(t.astype("datetime64[s]").astype("datetime64[Y]")==np.datetime64(year))
 yy=y[sel]; rr=ref[sel]; wrong=rr!=yy; mo=modal[sel]!=rr
 wt=np.where(yy,50./yy.sum(),50./(~yy).sum())
 base=float(wt@(~wrong));on=x["on"][sel];idx=x["idx"][sel]
 potential=on&wrong
 gain=float(wt@potential);unique=potential&~mo
 needed=int(np.searchsorted(np.cumsum(np.sort(wt[potential])[::-1]),60-base)+1)
 O=t[sel]-h
 month=O.astype("datetime64[s]").astype("datetime64[M]")
 by_origin={k:i for i,k in enumerate(O)}
 choices=[]
 for g in np.unique(idx[on]):
  a0=O[on&(idx==g)]
  assert len(a0)==3 and np.all(np.diff(a0)==h)
  blocks=[]
  for j in range(-5,6):
   q=a0+j*7*h
   if q[0].astype("datetime64[s]").astype("datetime64[M]")!=month[by_origin[a0[0]]]:continue
   if all(i in by_origin for i in q):blocks.append([by_origin[i] for i in q])
  assert len(blocks)>0
  choices.append(np.asarray(blocks))
 scores=[];rejected=0
 while len(scores)<4000:
  ix=np.concatenate([q[rng.integers(len(q))] for q in choices])
  if len(set(ix))!=len(ix):
   rejected+=1;assert rejected<40000;continue
  scores.append(float((wt*wrong)[ix].sum()))
 scores=np.asarray(scores)
 results[year]=dict(n=len(yy),base=base,origins=int(on.sum()),windows=len(choices),potential=int(potential.sum()),
  potential_by_class=[int((potential&~yy).sum()),int((potential&yy).sum())],oracle=base+gain,
  unique_beyond_modal=int(unique.sum()),gain_beyond_modal=float(wt@unique),min_necessary=needed if needed<=potential.sum() else None,
  window_choices=[int(len(q)) for q in choices],rejected=rejected,matched_null_ge=float(100*(scores>=gain-1e-10).mean()),matched_null_median_oracle=base+float(np.median(scores)))
print(json.dumps(results,indent=2))

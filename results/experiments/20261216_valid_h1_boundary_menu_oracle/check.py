import json,sys,numpy as np
from pathlib import Path
from hashlib import sha1
p=Path(sys.argv.pop(1)).read_bytes()
assert sha1(f"blob {len(p)}\0".encode()+p).hexdigest()=="aeb9f995b10b0f056d4df8932670e5c433503bf5"
results=[]
def capture(*row):results.append(row)
src=p.decode().replace(" out={}"," capture(t,y,thr,test,avail,pred)\n return\n out={}",1)
src=src.replace('"responses":responses}', '"responses":responses,"capture":capture}')
assert "capture(t,y" in src and '"capture":capture' in src
exec(compile(src,"<frozen_boundary_parent>","exec"),{"__name__":"__main__","capture":capture})
assert len(results)==1
t,y,th,test,avail,P=results[0];ref=P["cut"]>th
out={}
for year,ex in [(2020,56.19871622022108),(2021,53.54010408077837)]:
 date=lambda z:int(np.datetime64(f"{z}-01-01","s").astype("int64"))
 q=test&(t>=date(year))&(t<date(year+1));Y=y[q];base=ref[q]
 W=np.where(Y,50/Y.sum(),50/(~Y).sum())
 good=Y==base
 score=lambda G:float(W@G)
 A={k:(x[q]>th[q])==Y for k,x in P.items() if k!="cut"}
 assert abs(score(A["expert"])-ex)<1e-10
 R={k:g&~good for k,g in A.items()}
 assert all(not(R[k]&~avail[q]).any() for k in R)
 trunk=R["price"]|R["fixed"]
 def fmt(g):return dict(corrections=int(g.sum()),by_class=[int((g&~Y).sum()),int((g&Y).sum())],oracle=score(g|good))
 out[year]=dict(total=len(Y),baseline=score(good),individual={k:fmt(g) for k,g in R.items()},trunk=fmt(trunk),expert_add=fmt(trunk|R["expert"]),rotate_add=fmt(trunk|R["rotate"]),complete=fmt(trunk|R["expert"]|R["rotate"]),expert_unique=int((R["expert"]&~trunk).sum()),rotate_unique=int((R["rotate"]&~trunk).sum()),only_expert_vs_rotate=int((R["expert"]&~trunk&~R["rotate"]).sum()),only_rotate_vs_expert=int((R["rotate"]&~trunk&~R["expert"]).sum()))
print(json.dumps(out,indent=2))

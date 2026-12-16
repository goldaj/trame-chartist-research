import json,sys,numpy as np
from pathlib import Path
from hashlib import sha1
p=Path(sys.argv.pop(1)).read_bytes()
assert sha1(f"blob {len(p)}\0".encode()+p).hexdigest()=="254adf757b13ea802f13d40eb0ef2c83fb5531f2"
results=[]
def capture(*row):results.append(row)
src=p.decode().replace(" out={}"," capture(t,h,y,p,thr,test,avail,elig,codes,pred)\n return\n out={}",1)
src=src.replace('"hour_features":hour_features}', '"hour_features":hour_features,"capture":capture}')
assert "capture(t,h" in src and '"capture":capture' in src
exec(compile(src,"<frozen_sampling_parent>","exec"),{"__name__":"__main__","capture":capture})
assert len(results)==1
t,h,y,p,th,test,avail,elig,codes,P=results[0];ref=p>th
def query(train,invoke):
 out=p.copy();r=y-p
 for j in np.flatnonzero(test&avail):
  t0=t[j]-h
  ii=np.flatnonzero(elig&(t>t0-180*h)&(t<=t0))
  if not len(ii):continue
  assert t[ii[-1]]<=t[j]-h
  side=ii[ref[ii]==ref[j]]
  parent=r[side].sum()/(len(side)+8)
  a=ii[train[ii]==invoke[j]]
  out[j]=np.clip(p[j]+.5*(r[a].sum()+8*parent)/(len(a)+8),0,1)
 return out
np.testing.assert_allclose(query(codes["recoup"],codes["recoup"]),P["recoup"],rtol=0,atol=1e-14)
Mix={key:query(codes["recoup"],codes[key]) for key in ("even","odd")}
for key,x in Mix.items():np.testing.assert_allclose(x[codes[key]==codes["recoup"]],P["recoup"][codes[key]==codes["recoup"]],rtol=0,atol=1e-14)
out={}
for year,ex in [(2020,52.386485246904144),(2021,51.2978429369705)]:
 day=lambda z:int(np.datetime64(f"{z}-01-01","s").astype("int64"))
 q=test&(t>=day(year))&(t<day(year+1));Y=y[q];base=ref[q]
 W=np.where(Y,50/Y.sum(),50/(~Y).sum())
 good=Y==base
 score=lambda G:float(W@G)
 A={k:(x[q]>th[q])==Y for k,x in P.items() if k!="twin"}
 R={k:g&~good for k,g in A.items()}
 assert abs(score(A["recoup"])-ex)<1e-10
 out[year]=dict(total=len(Y),baseline=score(good),oracle_all=score(good|R["recoup"]|R["even"]|R["odd"]),oracle_recoup=score(good|R["recoup"]),arms={})
 for key,x in Mix.items():
  g=(x[q]>th[q])==Y;r=R[key]&~R["recoup"]
  eq=codes[key][q]==codes["recoup"][q]
  blinded=g&~good&~R["recoup"]
  out[year]["arms"][key]=dict(sampling_BA=score(A[key]),only_inference_BA=score(g),new=int(r.sum()),same_input_today=int((r&eq).sum()),different_input_today=int((r&~eq).sum()),only_inference_new=int(blinded.sum()),only_inference_overlap=int((blinded&r).sum()))
print(json.dumps(out,indent=2))

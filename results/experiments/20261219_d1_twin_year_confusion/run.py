import hashlib, json, sys
from pathlib import Path
import numpy as np
def ts(s):return int(np.datetime64(s,"s").astype(int))
with np.load(sys.argv[1],allow_pickle=False) as z:
 hh=hashlib.sha256()
 for k in z.files:hh.update(k.encode());hh.update(z[k].tobytes())
 h=hh.hexdigest();assert h=="9b43ac67c01ec84a4d53fdd4f680b07df83ead3fe0014b1d3eb5f09295ceb7a0"
 t=z["t"];assert t.max()<ts("2022-01-01")
 y=z["y"]; pred=z["additive"]>z["prior"]
rows={};draw=[]
rng=np.random.default_rng(20261219)
for yr in (2020,2021):
 a=ts(f"{yr}-01-01");b=ts(f"{yr+1}-01-01")
 w=(t>=a)&(t<b);Y=y[w];P=pred[w];assert len(Y)==(366 if yr==2020 else 365) and np.all(np.diff(t[w])==86400)
 items=[Y,~Y,Y&P,~Y&~P]; ns,nn,tp,tn=[int(x.sum()) for x in items]
 r1=100*tp/ns;r0=100*tn/nn
 rows[str(yr)]={"n":len(Y),"tp":tp,"fn":ns-tp,"tn":tn,"fp":nn-tn,
    "actual_up_pct":100*ns/len(Y),"predicted_up_pct":float(100*P.mean()),
    "up_recall":r1,"not_up_recall":r0,"BA":.5*(r1+r0)}
 g=(t[w]-a)//604800; n=int(g.max())+1
 Agg=np.array([np.bincount(g,weights=x,minlength=n) for x in items])
 A,B,C,D=Agg[:,rng.integers(0,n,(4000,n))].sum(axis=2)
 assert (A>0).all() and (B>0).all()
 draw.append(50*(C/A+D/B))
x,y=rows.values()
obs=y["BA"]-x["BA"]; dx=.5*(y["up_recall"]-x["up_recall"]);dy=.5*(y["not_up_recall"]-x["not_up_recall"])
assert abs(dx+dy-obs)<1e-10
print(json.dumps({"rows":rows,"BA_delta_pp":obs,"contribution_up_pp":dx,"contribution_not_up_pp":dy,
 "block_percentiles_5_95":np.quantile(draw[1]-draw[0],[.05,.95]).tolist(),"bank_sha256":h},indent=2))

from pathlib import Path
from hashlib import sha1
import json,sys,numpy as np
parent=Path(sys.argv.pop(1)).read_bytes()
assert sha1(f"blob {len(parent)}\0".encode()+parent).hexdigest()=="e2691eb799fb371a281debdea358de84c31a4a8d"
s=parent.decode()
start=s.index(" avail=(f[:,0]>=0)&(g[:,0]>=0)")
s=s[:start]+''' masks={"original":f[:,0]>=0,"reverse":g[:,0]>=0,"joint":(f[:,0]>=0)&(g[:,0]>=0)}
 out={}
 for year in (2020,2021):
  sel=(t>=ep(f"{year}-01-01"))&(t<ep(f"{year+1}-01-01"))
  yy=y[sel];good=(p[sel]>thr[sel])==yy
  ba=lambda v:50*float(v[yy].mean()+v[~yy].mean())
  base=ba(good);arms={}
  for k,raw in masks.items():
   e=raw[sel]; oracle=ba(good|e)
   cap=min(100,base+50*e.sum()/min(yy.sum(),(~yy).sum()))
   assert base<=oracle<=cap+1e-8
   arms[k]=dict(support=int(e.sum()),repairs=int((e&~good).sum()),oracle=oracle,cap_without_error_inspection=float(cap))
  out[year]=dict(n=int(sel.sum()),base=base,arms=arms)
 print(json.dumps(out,indent=2))
if __name__=="__main__":main()
'''
exec(compile(s,"<pinned_excursion_parent>","exec"),{"__name__":"__main__"})

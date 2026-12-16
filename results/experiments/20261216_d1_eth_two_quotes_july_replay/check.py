from pathlib import Path
from hashlib import sha1
import json,sys,numpy as np
x,v,p,b=sys.argv[1:]
def run(file,sha):
 frozen=Path(file).read_bytes()
 assert sha1(f"blob {len(frozen)}\0".encode()+frozen).hexdigest()==sha
 s=frozen.decode().replace(' out={}',' capture(t,y,thr,test,avail,pred)\n  return\n out={}',1)
 # Put only the capture/return inside the parent main(), suppress its summary.
 s=s.replace('  return\n out={}',' return\n out={}',1)
 s=s.replace('"hour_features":hour_features}', '"hour_features":hour_features,"capture":capture}')
 got=[]
 def capture(t,y,th,test,av,pred):
  got.append((t,y,th,test,av,pred))
 sys.argv=[file,p,b]
 exec(compile(s,file,"exec"),{"__name__":"__main__","capture":capture})
 assert len(got)==1
 return got[0]
from research.token_grammar.triangleecho_h1_864 import tape
from research.s3r_exotic.perpdistance_h1_230 import exact
xx=run(x,"06b2f03655e1294c359f96c3c0720851aa746cfa")
t,y,th,test,av,P=xx
us,pu,ru=tape(Path(v),"ETHUSDT")
btc,pb,rb=tape(Path(v),"ETHBTC")
orig=t-86400
keys=orig[:,None]-np.arange(1,50)*3600
assert (keys<orig[:,None]).all()
z=exact(us,keys);w=exact(btc,keys)
fresh=(np.isfinite(z)&np.isfinite(w)).all(1)
zc=z[:,0]<z[:,24];wc=w[:,0]<w[:,24]
use=fresh&zc&wc
late=fresh&(z[:,24]<z[:,48])&(w[:,24]<w[:,48])
assert not (use&~fresh).any()
base=P["twin"]; exp=P["pressure"]
import csv
from zipfile import ZipFile
from hashlib import sha256
p=Path(v)/"world_0416_eth_archive/ETHUSDT-1h-2021-07.zip"
assert sha256(p.read_bytes()).hexdigest()=="7048eb9eec2a091a3550f16870b93165eb21885ba6e217dac28682aebf248241"
supp={}
with ZipFile(p) as arc:
 reader=csv.reader(arc.read(arc.namelist()[0]).decode().splitlines())
 for row in reader:
  s,e=int(row[0]),int(row[6])
  assert e==s+3599999 and s%3600000==0 and float(row[5])>0
  ts=s//1000+3600
  assert ts not in supp
  supp[ts]=np.log(float(row[4]))
assert len(supp)==744 and not (us.keys()&supp.keys())
m=exact({**us,**supp},keys);fresh_new=(np.isfinite(m)&np.isfinite(w)).all(1)
use_new=fresh_new&(m[:,0]<m[:,24])&wc
assert not (fresh&~fresh_new).any()
np.testing.assert_array_equal(use_new[fresh],use[fresh])
pred0=np.where(use,exp,base);pred1=np.where(use_new,exp,base)
np.testing.assert_array_equal(pred0[fresh],pred1[fresh])
sel=test&av&(t>=int(np.datetime64("2021-01-01","s").astype("int64")))&(t<int(np.datetime64("2022-01-01","s").astype("int64")))
out=dict(old_support=int((sel&fresh).sum()),new_support=int((sel&fresh_new).sum()),old_active=int((sel&use).sum()),new_active=int((sel&use_new).sum()),metrics={})
for name,ss in (("year",sel),("new_dates",sel&fresh_new&~fresh)):
 yy=y[ss]; thh=th[ss];ref=base[ss]>thh
 rows={}
 for k,pred in (("twin",base),("old",pred0),("new",pred1)):
  pr=pred[ss];u=pr>thh;g=u==yy
  rows[k]=dict(ba=float(50*(g[yy].mean()+g[~yy].mean())),brier=float(((pr-yy)**2).mean()),repair=int(((u!=ref)&g).sum()),harm=int(((u!=ref)&~g).sum()))
 out["metrics"][name]=dict(n=int(ss.sum()),scores=rows,decision_changes=int((((pred0>th)!=(pred1>th))&ss).sum()))
print(json.dumps(out,indent=2))

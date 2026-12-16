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
xx=run(x,"06b2f03655e1294c359f96c3c0720851aa746cfa")
t,y,th,test,av,P=xx
from hashlib import sha256
from csv import reader
raw=(Path(v)/"world_cfe_vx_volume/cfe_vx_2017_2021.csv").read_bytes()
assert sha256(raw).hexdigest()=="54484e830a7f7cd318ca7efb2bc5347953914a6727dda2f8ad3a23343c412e7e"
rows=list(reader(raw.decode().splitlines()))
ds=np.array([r[0] for r in rows],dtype="datetime64[D]").astype("int64")
values=np.array([r[1:] for r in rows],dtype="int64")
assert len(ds)==1260 and (values>0).all() and (np.diff(ds)>0).all()
assert ds.max()<np.datetime64("2022-01-01","D").astype("int64")
origin=t//86400-1
release=ds[1:]+1
q=np.searchsorted(release,origin,side="right")-1
j=np.maximum(q,3)
fresh=(q>=3)&(origin-ds[j]<=7)
assert np.all(release[j[fresh]]<=origin[fresh])
assert np.all(ds[j[fresh]]<release[j[fresh]])
vv=values[:,0]; oo=values[:,1]; base=P["twin"]; exp=P["pressure"]
up=vv[j]>vv[j-1]; down=oo[j]<oo[j-1]
old=(vv[j-1]>vv[j-2])&(oo[j-1]<oo[j-2])
ratio=vv[j]*oo[j-1]>vv[j-1]*oo[j]
out={}
for year in (2020,2021):
 sel=test&av&(t>=int(np.datetime64(f"{year}-01-01","s").astype("int64")))&(t<int(np.datetime64(f"{year+1}-01-01","s").astype("int64")))
 Y=y[sel];h=th[sel];p0=base[sel]; ref=p0>h
 groups=t[sel].astype("datetime64[s]").astype("datetime64[M]")
 M=np.array([groups==k for k in np.unique(groups)],int)
 I=np.random.default_rng(20261216).integers(len(M),size=(4000,len(M)));dd=lambda z:z[I].sum(1)
 models={"twin":np.zeros(len(t),bool),"support_only":fresh,"vol_rise":fresh&up,"oi_fall":fresh&down,"both":fresh&up&down,"stale_both":fresh&old,"ratio":fresh&ratio}
 scores={}
 good0=ref==Y
 for k,f in models.items():
  pp=np.where(f,exp,base)[sel];d=pp>h;G=d==Y;df=G.astype(int)-good0.astype(int); loss=(p0-Y)**2-(pp-Y)**2
  bs=50*(dd(M@(df*Y))/dd(M@Y)+dd(M@(df*~Y))/dd(M@~Y))
  scores[k]=dict(ba=float(50*(G[Y].mean()+G[~Y].mean())),brier=float(((pp-Y)**2).mean()),accepted=int((sel&f).sum()),repair=int(((d!=ref)&G).sum()),harm=int(((d!=ref)&~G).sum()),ci95=np.quantile(bs,[.025,.975]).tolist(),gain_brier_ci=np.quantile(dd(M@loss)/dd(M.sum(1)),[.025,.975]).tolist())
 out[year]=dict(n=int(sel.sum()),fresh=int((sel&fresh).sum()),scores=scores)
print(json.dumps(out,indent=2))

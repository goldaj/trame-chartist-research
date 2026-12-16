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
from research.s3r_d1.treasury import source
xx=run(x,"06b2f03655e1294c359f96c3c0720851aa746cfa")
t,y,th,test,av,P=xx
pins=["526ee267e36f080d5519445b711a09683dcd01df2f71775424280d126cff0561","59444366e710574c87cce249192d24dcb688915df77533757d0786e6f3cc9736","879fb2f5bb2f0cee08971ba17fd2e98f304342c64622ce2ecad267a40ad430ef"]
rows={}
h=86400
for yr,sha in zip((2019,2020,2021),pins):
 meta,val=source(Path(v)/"treasury_sources",yr)
 assert meta["sha256"]==sha
 rows.update(val)
dates=np.array(sorted(rows));vals=np.array([rows[d] for d in dates])
orig=t-h
idx=np.searchsorted(dates+3*h,orig,side="right")-1
q=np.maximum(idx,30)
w=vals[q[:,None]-np.arange(31)]
fresh=(idx>=30)&(orig-dates[q]<=8*h)&(dates[q]<int(np.datetime64("2021-12-06","s").astype("int64")))&np.isfinite(w).all((1,2))
assert np.all(dates[q[fresh]]+3*h<=orig[fresh])
d=-np.diff(np.rint(np.nan_to_num(w[:,:,2])*100).astype(np.int64),axis=1)
assert d.shape[1]==30 and np.all(np.diff(dates)>0)
def activity(j):return 4*np.square(d[:,j:j+5]).sum(1)>np.square(d[:,j+5:j+25]).sum(1)
use=fresh&activity(0);late=fresh&activity(5)
spread=fresh&(np.round(np.var(d[:,:5],axis=1)-np.var(d[:,5:25],axis=1),8)>0)
base=P["twin"]; exp=P["pressure"]
out={}
for year in (2020,2021):
 sel=test&av&(t>=int(np.datetime64(f"{year}-01-01","s").astype("int64")))&(t<int(np.datetime64(f"{year+1}-01-01","s").astype("int64")))
 yy=y[sel];h=th[sel];p0=base[sel]; ref=p0>h
 groups=t[sel].astype("datetime64[s]").astype("datetime64[M]")
 M=np.array([groups==k for k in np.unique(groups)],int)
 I=np.random.default_rng(20261216).integers(len(M),size=(4000,len(M)));dd=lambda z:z[I].sum(1)
 models={"twin":base,"unrestricted":exp,"same_support":np.where(fresh,exp,base),"rms_energy":np.where(use,exp,base),"witness":np.where(late,exp,base),"demeaned_up":np.where(spread,exp,base)}
 scores={}
 good0=ref==yy
 for k,pred in models.items():
  pp=pred[sel]; D=pp>h; G=D==yy; df=G.astype(int)-good0.astype(int); loss=(p0-yy)**2-(pp-yy)**2
  bs=50*(dd(M@(df*yy))/dd(M@yy)+dd(M@(df*~yy))/dd(M@~yy))
  scores[k]=dict(ba=float(50*(G[yy].mean()+G[~yy].mean())),brier=float(((pp-yy)**2).mean()),repair=int(((D!=ref)&G).sum()),harm=int(((D!=ref)&~G).sum()),ci95=np.quantile(bs,[.025,.975]).tolist(),gain_brier_ci=np.quantile(dd(M@loss)/dd(M.sum(1)),[.025,.975]).tolist())
 out[year]=dict(n=int(sel.sum()),fresh=int((sel&fresh).sum()),use=int((sel&use).sum()),witness=int((sel&late).sum()),demeaned_days=int((sel&spread).sum()),scores=scores)
print(json.dumps(out,indent=2))

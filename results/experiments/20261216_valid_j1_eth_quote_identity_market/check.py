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
bc,pc,rc=tape(Path(v),"BTCUSDT")
u=exact(bc,keys)
fresh=fresh&np.isfinite(u).all(1)
e=z[:,0]-z[:,24];b=u[:,0]-u[:,24];r=w[:,0]-w[:,24]
res=(r-(e-b))*1e4
real=fresh&(e<0)&(r<0);ident=fresh&(e<np.minimum(b,0))
out={}
for year in (2020,2021):
 sel=test&av&(t>=int(np.datetime64(f"{year}-01-01","s").astype("int64")))&(t<int(np.datetime64(f"{year+1}-01-01","s").astype("int64")))
 yy=y[sel];h=th[sel];p0=base[sel]; ref=p0>h
 groups=t[sel].astype("datetime64[s]").astype("datetime64[M]")
 M=np.array([groups==k for k in np.unique(groups)],int)
 I=np.random.default_rng(20261216).integers(len(M),size=(4000,len(M)));dd=lambda z:z[I].sum(1)
 scores={}
 good0=ref==yy
 models={"twin":base,"support_only":np.where(fresh,exp,base),"direct":np.where(real,exp,base),"identity":np.where(ident,exp,base)}
 for k,pred in models.items():
  pp=pred[sel];d=pp>h;G=d==yy; df=G.astype(int)-good0.astype(int); loss=(p0-yy)**2-(pp-yy)**2
  bs=50*(dd(M@(df*yy))/dd(M@yy)+dd(M@(df*~yy))/dd(M@~yy))
  scores[k]=dict(ba=float(50*(G[yy].mean()+G[~yy].mean())),brier=float(((pp-yy)**2).mean()),repair=int(((d!=ref)&G).sum()),harm=int(((d!=ref)&~G).sum()),ci95=np.quantile(bs,[.025,.975]).tolist(),gain_brier_ci=np.quantile(dd(M@loss)/dd(M.sum(1)),[.025,.975]).tolist())
 diff=real^ident
 out[year]=dict(n=int(sel.sum()),fresh=int((sel&fresh).sum()),direct_days=int((sel&real).sum()),identity_days=int((sel&ident).sum()),mask_difference=int((sel&diff).sum()),prediction_diff=int((sel&diff&((exp>th)!=(base>th))).sum()),count_in_rising_BTC=int((sel&fresh&(b>0)&(e<0)).sum()),direct_in_rising_BTC=int((sel&real&(b>0)).sum()),residual_abs_bps=np.quantile(np.abs(res[sel&fresh]),[.5,.95,1]).tolist(),scores=scores)
print(json.dumps(out,indent=2))

from pathlib import Path
from hashlib import sha1
import sys
parent=Path(sys.argv.pop(1)).read_bytes()
assert sha1(f"blob {len(parent)}\0".encode()+parent).hexdigest()=="e7f10f315261c42d0c0324501eac38d6bacb5002"
src=parent.decode()
src=src.replace("ii=np.flatnonzero(eligible&(t>t0-30*D)&(t<=t0))","lo=t.searchsorted(t0-WINDOW*D,side='right'); hi=t.searchsorted(t0,side='right')\n  ii=lo+np.flatnonzero(eligible[lo:hi])")
src=src.replace('f,av=minute_hours(t,Path("input"))','f,av=responses(B,c,a,t,h)')
assert 'f,av=responses(B,c,a,t,h)' in src
start=src.index(" n=lambda col:")
src=src[:start]+''' cold=avail&(t-14*h>=ep("2020-01-01")+h)
 dec=avail&(t-14*h>=ep("2019-12-01")+h)
 pivot=27*side+9*(f[:,0]+1)+f[:,1]
 codes=dict(simultaneous=pivot,lead=3*pivot+f[:,2],rotated=3*pivot+f[:,3])
 models={}
 for k,c0 in codes.items():
  packs={}
  for win,arms in [(30,{"cold":cold,"dec":dec}),(90,{"cold":cold,"dec":dec,"full":avail})]:
   globals()["WINDOW"]=win
   packs[win]={name:replay(t,h,p,side,c0,y-p,(tr|test)&eligible,eligible,test,"online") for name,eligible in arms.items()}
  models[k]=packs
 for k,packs in models.items():
  for win,arms in packs.items():
   for name,z in arms.items():
    flush=ep("2020-01-01")+win*D+17*h
    np.testing.assert_array_equal(arms["cold"][t>=flush],z[t>=flush])
 out={}
 periods=(("jan","2020-01-01","2020-02-01"),("quarter","2020-01-01","2020-04-01"),("2020","2020-01-01","2021-01-01"),("2021","2021-01-01","2022-01-01"))
 for name,a,b in periods:
  sel=(t>=ep(a))&(t<ep(b))
  yy=y[sel]; th=thr[sel]
  groups=t[sel].astype("datetime64[s]").astype("datetime64[M]")
  M=np.array([groups==k for k in np.unique(groups)],int)
  I=np.random.default_rng(20261216).integers(len(M),size=(4000,len(M))); dd=lambda z:z[I].sum(1)
  def score(x,q):
   x=x[sel];q=q[sel]
   g=(x>th)==yy;g0=(q>th)==yy
   d=g.astype(int)-g0.astype(int); l=(q-yy)**2-(x-yy)**2
   bs=50*(dd(M@(d*yy))/dd(M@yy)+dd(M@(d*~yy))/dd(M@~yy))
   res=dict(ba=float(50*(g[yy].mean()+g[~yy].mean())),brier=float(((x-yy)**2).mean()),probs=int((x!=q).sum()),directions=int((g!=g0).sum()))
   if len(M)>1:
    res["ba_gain_ci"]=np.quantile(bs,[.025,.975]).tolist()
    res["brier_gain_ci"]=np.quantile(dd(M@l)/dd(M.sum(1)),[.025,.975]).tolist()
   return res
  out[name]=dict(n=int(sel.sum()),cut=score(p,p),models={k:{w:{arm:score(z,bra["cold"]) for arm,z in bra.items()} for w,bra in packs.items()} for k,packs in models.items()})
 print(json.dumps({"train":{"cold":int((tr&cold).sum()),"dec":int((tr&dec).sum()),"full":int(initial.sum())},"results":out},indent=2))
if __name__=="__main__":main()
'''

import numpy as np,json
from hashlib import sha256
from research.s3r_exotic.ethphase_source import MONTHS,load_month
from research.s3r_exotic.perpdistance_h1_230 import exact
root=Path(".")
file=(root/"research/s3r_exotic/ethphase_pins.json").read_bytes()
assert sha256(file).hexdigest()=="026c42289b020065c1fd1229ffdd9ff9b6b7ab07d8ef77468221e631c40ba1cf"
pin=json.loads(file); eth={}
for month in MONTHS:
 info,v=load_month(root/"ethphase_sources",month,False)
 assert info["sha256"]==pin[month] and not eth.keys()&v.keys()
 eth.update(v)
for m,sha,n in (("2019-10","97d124afffada696e176ccd21f1799ecb281dbc4b882d01d4c9d1293a7b04c9e",744),("2019-11","cf131e390e6046cd37bc2d08611a0d6d0a0a3d262639e2ef578644fbff12d11e",716),("2019-12","2920a77c4a6e9f73dc0477bb1f77edf9988969a9359c1226cba6c1b6f8452c3b",744)):
 meta,warm=load_month(root/"world_0416_eth_archive",m,False)
 assert meta["sha256"]==sha and len(warm)==n
 assert not warm.keys()&eth.keys()
 eth.update(warm)
def enc(z,s):
 b=np.sign(np.diff(z,axis=1));e=np.sign(np.diff(s,axis=1))
 m=np.sign((b*e).sum(1))+1
 lag=np.sign((b[:,1:]*e[:,:-1]).sum(1))+1
 rot=np.sign((b[:,1:]*np.roll(e,4,axis=1)[:,:-1]).sum(1))+1
 return np.c_[np.sign(z[:,-1]-z[:,0]),m,lag,rot].astype(int)
def responses(B,c,a,t,h):
 keys=t[:,None]-h*np.arange(14,1,-1)
 assert keys.shape[1]==13 and (keys<t[:,None]-h).all()
 j,v=B["exact"](c,keys)
 bars=a[j]
 w=exact(eth,keys);ve=np.isfinite(w)&(w>0)
 ok=v.all(1)&ve.all(1)
 out=np.zeros((len(t),4),int)
 out[ok]=enc(np.log(bars[ok,:,3]),np.log(w[ok]))
 return out,ok
z=np.cumsum(np.r_[0,1,-1,1,-1,1,1,1,1,-1,-1,-1,1])[None,:]
w=np.cumsum(np.r_[0,-1,1,-1,1,1,1,1,-1,-1,-1,1,1])[None,:]
r=enc(z,w); assert r[0,2]==2
np.testing.assert_equal(r,enc(z+20,w-13))
exec(compile(src,"<pinned_H1_m1_parent>","exec"),{"__name__":"__main__","responses":responses,"WINDOW":30})

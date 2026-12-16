from pathlib import Path
from hashlib import sha1
import sys
parent=Path(sys.argv.pop(1)).read_bytes()
assert sha1(f"blob {len(parent)}\0".encode()+parent).hexdigest()=="e7f10f315261c42d0c0324501eac38d6bacb5002"
src=parent.decode()
src=src.replace("ii=np.flatnonzero(eligible&(t>t0-30*D)&(t<=t0))","lo=t.searchsorted(t0-30*D,side='right'); hi=t.searchsorted(t0,side='right')\n  ii=lo+np.flatnonzero(eligible[lo:hi])")
src=src.replace('f,av=minute_hours(t,Path("input"))','f,av=responses(B,c,a,t,h)')
assert 'f,av=responses(B,c,a,t,h)' in src
start=src.index(" n=lambda col:")
src=src[:start]+''' cold=avail&(t-14*h>=ep("2020-01-01")+h)
 ci=tr&cold
 ei=ci|(test&cold)
 pivot=27*side+9*(f[:,0]+1)+f[:,1]
 codes=dict(simultaneous=pivot,lead=3*pivot+f[:,2],rotated=3*pivot+f[:,3])
 models={}
 for k,c0 in codes.items():
  models[k]=(replay(t,h,p,side,c0,y-p,ei,cold,test,"online"),replay(t,h,p,side,c0,y-p,elig,avail,test,"online"))
 assert not ci.any()
 out={}
 for name,a,b in (("jan","2020-01-01","2020-02-01"),("2020_first_half","2020-01-01","2020-07-01"),("2020","2020-01-01","2021-01-01"),("2021","2021-01-01","2022-01-01")):
  sel=(t>=ep(a))&(t<ep(b))
  yy=y[sel]; th=thr[sel]
  def score(x):
   q=x[sel];g=(q>th)==yy
   return dict(ba=float(50*(g[yy].mean()+g[~yy].mean())),brier=float(((q-yy)**2).mean()))
  out[name]=dict(n=int(sel.sum()),cut=score(p),cold_available=int((sel&cold).sum()),warm_available=int((sel&avail).sum()),models={k:dict(cold=score(q),warm=score(z),prob_changed=int((sel&(q!=z)).sum()),decision_changed=int((sel&((q>thr)!=(z>thr))).sum())) for k,(q,z) in models.items()})
 last={}
 for k,(q,z) in models.items():
  np.testing.assert_array_equal(q[t>=ep("2020-02-01")],z[t>=ep("2020-02-01")])
  d=t[test&(q!=z)]
  last[k]=str(d.max().astype("datetime64[s]")) if len(d) else None
 print(json.dumps({"warm_train":int(initial.sum()),"cold_train":int(ci.sum()),"last_change_utc":last,"results":out},indent=2))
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
meta,warm=load_month(root/"world_0416_eth_archive","2019-12",False)
assert meta["sha256"]=="2920a77c4a6e9f73dc0477bb1f77edf9988969a9359c1226cba6c1b6f8452c3b" and len(warm)==744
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
exec(compile(src,"<pinned_H1_m1_parent>","exec"),{"__name__":"__main__","responses":responses})

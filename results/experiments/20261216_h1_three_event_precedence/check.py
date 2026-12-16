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
src=src[:start]+''' pivot=9*side+3*(f[:,0]+1)+f[:,1]+1
 codes=dict(bilan=pivot,precedence=27*pivot+f[:,2],rank=27*pivot+f[:,3],rotate=27*pivot+f[:,4])
 pred={"cut":p}
 for name,raw in codes.items():pred[name]=replay(t,h,p,side,raw,y-p,elig,avail,test,"online")
 out={}
 for year in (2020,2021):
  sel=(t>=ep(f"{year}-01-01"))&(t<ep(f"{year+1}-01-01")); yy=y[sel]; th=thr[sel]
  ref=p[sel]>th; good0=ref==yy
  groups=t[sel].astype("datetime64[s]").astype("datetime64[M]")
  M=np.array([groups==k for k in np.unique(groups)],dtype=np.int64)
  i=np.random.default_rng(20261216).integers(len(M),size=(4000,len(M))); den=M.sum(1)[i].sum(1)
  sc={}
  for k,q in pred.items():
   pp=q[sel]; v=pp>th; good=v==yy; diff=good.astype(int)-good0.astype(int); loss=(p[sel]-yy)**2-(pp-yy)**2
   dd=lambda z:z[i].sum(1)
   boots=50*(dd(M@(diff*yy))/dd(M@yy)+dd(M@(diff*~yy))/dd(M@~yy))
   sc[k]=dict(ba=50*float(good[yy].mean()+good[~yy].mean()),brier=float(np.square(pp-yy).mean()),repair=int(((v!=ref)&good).sum()),harm=int(((v!=ref)&~good).sum()),delta_ba_ci=np.quantile(boots,[.025,.975]).tolist(),gain_brier_ci=np.quantile(dd(M@loss)/den,[.025,.975]).tolist())
  out[year]=dict(changed_by_rotation=int((sel&avail&(f[:,2]!=f[:,4])).sum()),different_from_rank=int((sel&avail&(f[:,2]!=f[:,3])).sum()),cycle_count=int((sel&avail&((f[:,2]==0)|(f[:,2]==26))).sum()),n=int(sel.sum()),active=int((sel&avail).sum()),vocabulary={k:int(len(np.unique(raw[sel&avail]))) for k,raw in codes.items()},scores=sc)
 print(json.dumps({"train_n":int(initial.sum()),"years":out},indent=2))
if __name__=="__main__":main()
'''
import numpy as np
def enc(z):
 idx=np.arange(z.shape[1])[None,:]
 d=[];r=[]
 for a,b in [(-1,0),(0,1),(1,-1)]:
  ai=z==a;bi=z==b
  ca=ai.sum(1);cb=bi.sum(1)
  q=2*(bi*np.cumsum(ai,axis=1)).sum(1)-ca*cb
  rank=(bi*idx).sum(1)*ca-(ai*idx).sum(1)*cb
  d.append(np.sign(q)+1);r.append(np.sign(rank)+1)
 tern=lambda v:9*v[0]+3*v[1]+v[2]
 return tern(d),tern(r)
def responses(B,c,a,t,h):
 keys=t[:,None]-h*np.arange(13,1,-1)
 assert keys.shape[1]==12 and (keys<t[:,None]-h).all()
 j,v=B["exact"](c,keys)
 bars=a[j]
 ret=np.log(bars[:,:,3])-np.log(bars[:,:,0])
 assert np.isfinite(ret[v]).all()
 ret=np.where(v,ret,0.)
 select=np.argsort(-np.abs(ret),kind="stable",axis=1)[:,:6]
 z=np.zeros(ret.shape,dtype=int); row=np.arange(len(ret))[:,None]
 z[row,select]=np.sign(ret[row,select])
 pair,rank=enc(z);rot,_=enc(np.roll(z,4,axis=1))
 assert not np.isin(rank,(0,26)).any()
 return np.c_[np.sign(np.sign(ret).sum(1)).astype(int),np.sign(z.sum(1)).astype(int),pair,rank,rot],v.all(1)
synth=np.array([["ABC".index(k)-1 for k in "ABCCABBCA"]])
assert enc(synth)[0][0]==26 and enc(synth[:,::-1])[0][0]==0 and enc(synth)[1][0]==13
exec(compile(src,"<pinned_H1_m1_parent>","exec"),{"__name__":"__main__","responses":responses})

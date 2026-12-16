from pathlib import Path
from hashlib import sha1
import sys
parent=Path(sys.argv.pop(1)).read_bytes()
assert sha1(f"blob {len(parent)}\0".encode()+parent).hexdigest()=="e7f10f315261c42d0c0324501eac38d6bacb5002"
src=parent.decode()
src=src.replace("ii=np.flatnonzero(eligible&(t>t0-30*D)&(t<=t0))","lo=t.searchsorted(t0-30*D,side='right'); hi=t.searchsorted(t0,side='right')\n  ii=lo+np.flatnonzero(eligible[lo:hi])")
start=src.index("   emit=lambda")
end=src.index("  with gzip",start)
src=src.replace('f,av=minute_hours(t,Path("input"))','f,av=amplitudes(B,c,a,t,h,tr)')
assert 'f,av=amplitudes(B,c,a,t,h,tr)' in src
start=src.index(" n=lambda col:")
src=src[:start]+''' pivot=3*side+f[:,0]+1
 assert np.isin(f[:,1:],(0,1)).all()
 codes=dict(sign=pivot,absolute=2*pivot+f[:,1],relative=2*pivot+f[:,2],versioned=4*pivot+2*f[:,2]+f[:,3],dual=4*pivot+2*f[:,2]+f[:,1])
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
  out[year]=dict(absolute_diff=int((sel&avail&(f[:,1]!=f[:,2])).sum()),n=int(sel.sum()),active=int((sel&avail).sum()),vocabulary={k:int(len(np.unique(raw[sel&avail]))) for k,raw in codes.items()},scores=sc)
 print(json.dumps({"train_n":int(initial.sum()),"years":out},indent=2))
if __name__=="__main__":main()
'''
import numpy as np
def amplitudes(B,c,a,t,h,tr):
 key=t-2*h
 idx,ok=B["exact"](c,key)
 x=np.log(a[:,3]/a[:,0])
 good=ok&(idx>=168)
 z=np.zeros(len(t))
 for j in np.flatnonzero(good):
  k=idx[j]
  if c[k]-c[k-168]!=168*h:good[j]=False;continue
  z[j]=np.median(abs(x[k-168:k]))
 ref=np.median(abs(x[idx[tr&good]]))
 assert np.all(c[idx[good]]==key[good])
 f=np.stack([np.sign(x[idx]).astype(int),abs(x[idx])>ref,abs(x[idx])>z,z>ref],axis=1)
 return f,good
def dummy(c,k):
 j=np.searchsorted(c,k);v=j<len(c);j=np.minimum(j,len(c)-1)
 return j,v&(c[j]==k)
c=np.arange(360);x=np.ones((len(c),4));x[:,3]=np.exp(np.arange(len(c))/1000)
ts=c[169:350];tr=ts<220
a,_=amplitudes({"exact":dummy},c,x,ts,1,tr)
x[250:,3]*=1.5
b,_=amplitudes({"exact":dummy},c,x,ts,1,tr)
np.testing.assert_equal(a[ts<=251],b[ts<=251])
exec(compile(src,"<pinned_H1_m1_parent>","exec"),{"__name__":"__main__","amplitudes":amplitudes})
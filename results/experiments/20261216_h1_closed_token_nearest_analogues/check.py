from pathlib import Path
from hashlib import sha1
import sys
parent=Path(sys.argv.pop(1)).read_bytes()
assert sha1(f"blob {len(parent)}\0".encode()+parent).hexdigest()=="e7f10f315261c42d0c0324501eac38d6bacb5002"
src=parent.decode()
src=src.replace("ii=np.flatnonzero(eligible&(t>t0-30*D)&(t<=t0))","lo=t.searchsorted(t0-30*D,side='right'); hi=t.searchsorted(t0,side='right')\n  ii=lo+np.flatnonzero(eligible[lo:hi])")
start=src.index("   emit=lambda")
end=src.index("  with gzip",start)
src=src[:start]+"""   out[since+3600]=tuple(np.sign(np.diff(x[::10])).astype(int))
"""+src[end:]
start=src.index(" n=lambda col:")
src=src[:start]+''' def route(f,side,t,h,p,r,elig,activate,test,mode):
  output=p.copy(); ix=np.flatnonzero(test); ids=np.flatnonzero(elig)
  ti=t[ids]
  for j in ix:
   if not activate[j]:continue
   cut=t[ix[0]]-h if mode=="frozen" else t[j]-h
   end=np.searchsorted(ti,cut,side="right")
   sel=ids[max(0,end-720):end][::-1]
   sel=sel[side[sel]==side[j]]
   if mode!="recent":
    distance=np.count_nonzero(f[sel]!=f[j],axis=1)
    sel=sel[np.argsort(distance,kind="stable")]
   sel=sel[:64]
   if len(sel):
    assert sel.max()<j and t[sel].max()<=t[j]-h
    output[j]=np.clip(p[j]+.5*r[sel].sum()/(len(sel)+8),0,1)
  return output
 fixture=np.ones(16,bool); tiny=np.full(16,.5); yy=np.zeros(16); signs=np.zeros((16,6)); side0=np.zeros(16); idx=np.arange(16); test0=idx>6
 before=route(signs,side0,idx,1,tiny,yy,fixture,fixture,test0,"analog")
 yy[10]=1
 after=route(signs,side0,idx,1,tiny,yy,fixture,fixture,test0,"analog")
 np.testing.assert_array_equal(before[:11],after[:11]); assert np.any(before[11:]!=after[11:])
 pred={"cut":p}
 for name in ("analog","recent","frozen"):pred[name]=route(f,side,t,h,p,y-p,elig,avail,test,name)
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
  paired={}
  for k,cmp in (("analog","recent"),("analog","frozen")):
   q=pred[k][sel]; z=pred[cmp][sel]
   d=((q>th)==yy).astype(int)-((z>th)==yy).astype(int)
   b=50*(dd(M@(d*yy))/dd(M@yy)+dd(M@(d*~yy))/dd(M@~yy))
   loss=(z-yy)**2-(q-yy)**2
   paired[k+"_vs_"+cmp]=dict(ba_ci=np.quantile(b,[.025,.975]).tolist(),gain_brier_ci=np.quantile(dd(M@loss)/den,[.025,.975]).tolist())
  out[year]=dict(paired=paired,n=int(sel.sum()),active=int((sel&avail).sum()),scores=sc)
 print(json.dumps({"train_n":int(initial.sum()),"years":out},indent=2))
if __name__=="__main__":main()
'''
exec(compile(src,"<pinned_H1_m1_parent>","exec"),{"__name__":"__main__"})

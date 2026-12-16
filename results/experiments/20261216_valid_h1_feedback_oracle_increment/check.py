from pathlib import Path
from hashlib import sha1
import sys
a=Path(sys.argv.pop(1)).read_bytes()
assert sha1(f"blob {len(a)}\0".encode()+a).hexdigest()=="641b3d5796e5812bb830574daf8bcdbac276dade"
src=a.decode()
lo=src.index("  stats={}")
hi=src.index(" print(json.dumps",lo)
src=src[:lo]+'''  raw={"cut":base>th}
  raw.update({(k,m):pred[k,m][sel]>th for k in names for m in modes})
  aa=["cut"]+[(k,"delay7") for k in names]
  bb=aa+[(k,"online") for k in names]
  cc=aa+[(k,"frozen") for k in names]
  def stats(keys):
   seen={}
   for k in keys:seen.setdefault(raw[k].tobytes(),raw[k])
   d=np.asarray(list(seen.values())); v=d.sum(0)
   vote=np.where(2*v==len(d),raw["cut"],2*v>len(d))
   oracle=(d==yy).any(0)
   return len(d),score(vote==yy),oracle
  na,va,oa=stats(aa)
  nb,vb,ob=stats(bb)
  nc,vc,oc=stats(cc)
  # Size check: all two-new-branch subsets, not chosen by the outcomes.
  size_pairs=[stats(aa+[(k,"online") for k in names if k!=omit]) for omit in names]
  assert all(t[0]==nc for t in size_pairs)
  up=ob&~oa; slow=oc&~oa
  assert (oa<=ob).all() and (oa<=oc).all()
  delta=ob.astype(int)-oc.astype(int)
  bdiff=50*(dd(M@(delta*yy))/N1+dd(M@(delta*~yy))/N0)
  counts=lambda mask:[int((mask&yy).sum()),int((mask&~yy).sum())]
  result[year]=dict(n=int(sel.sum()),active=int((sel&avail).sum()),cut=score(good),
   menus={"delay":[na,va,score(oa)],"immediate":[nb,vb,score(ob)],"frozen":[nc,vc,score(oc)]},
   repaired_A=counts(oa&~good),only_immediate=counts(up&~slow),only_frozen=counts(slow&~up),common=counts(up&slow),
   by_family={k:counts((raw[k,"online"]==yy)&~oa) for k in names},
   equal_size_pairs={k:dict(n=tup[0],vote=tup[1],oracle=score(tup[2])) for k,tup in zip(names,size_pairs)},
   gain_immediate_vs_frozen_95=np.quantile(bdiff,[.025,.975]).tolist())
'''+src[hi:]
exec(compile(src,"<pinned_H1_audit>", "exec"),{"__name__":"__main__"})

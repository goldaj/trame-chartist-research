from pathlib import Path
from hashlib import sha1
import sys
a=Path(sys.argv.pop(1)).read_bytes()
assert sha1(f"blob {len(a)}\0".encode()+a).hexdigest()=="01f405859baf632f22895ead3937c4a4781d0d5a"
src=a.decode()
lo=src.index("  sc={}")
hi=src.index(" print(json.dumps",lo)
src=src[:lo]+'''  names=["twin","bilan","volume_retarde","volume_recent"]
  assert len({(pred[k][sel]>th).tobytes() for k in names+["volume_rotation"]})==5
  vote=lambda ks:np.mean([pred[k][sel] for k in ks],axis=0)>th
  corr={k:(pred[k][sel]>th)==yy for k in names+["volume_rotation"]}
  assert (corr["twin"]==good0).all()
  oracle=lambda ks:np.logical_or.reduce([corr[k] for k in ks])
  w=np.where(yy,50/yy.sum(),50/(~yy).sum())
  score=lambda a:float(w@a)
  base=oracle(names[:-1]); full=oracle(names); rot=oracle(names[:-1]+["volume_rotation"])
  fast=corr["volume_recent"]&~good0; lazy=corr["volume_retarde"]&~good0
  sig=lambda z:{"up":int((z&yy).sum()),"not_up":int((z&~yy).sum())}
  diff=full.astype(int)-base.astype(int)
  dd=lambda z:z[i].sum(1)
  boots=50*(dd(M@(diff*yy))/dd(M@yy)+dd(M@(diff*~yy))/dd(M@~yy))
  threshold=max(0.,60-score(good0))
  res=score(full)-score(good0)
  assert (base<=full).all() and (good0<=base).all()
  out[year]=dict(n=int(sel.sum()),twin=score(good0),oracle_without_immediate=score(base),oracle_immediate=score(full),oracle_rotated=score(rot),
   vote=score(vote(names)==yy),vote_rotated=score(vote(names[:-1]+["volume_rotation"])==yy),
   immediate_marginal=score(full)-score(base),marginal_95=np.quantile(boots,[.025,.975]).tolist(),
   only_immediate_beyond_entire_menu=sig(full&~base),common_immediate_delay=sig(fast&lazy),only_immediate_vs_delay=sig(fast&~lazy),only_delay_vs_immediate=sig(lazy&~fast),
   weighted_share_accessible_needed_for_60=threshold/res if res>0 else None)
'''+src[hi:]
exec(compile(src,"<pinned_volume_audit>","exec"),{"__name__":"__main__"})

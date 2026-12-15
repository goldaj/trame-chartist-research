from pathlib import Path
from hashlib import sha1
from contextlib import redirect_stdout
from io import StringIO
import json,sys
HOOK=""" want=(7,14) if B['START']==s('2021-01-01') else (6,4)
 assert (stats['clock']['repair'],stats['clock']['harm'])==want
 L=hit['clock'].astype(bool); D=hit['bare'].astype(bool)
 witness=(hit['reverse']!=b)|(hit['bare']!=b)|(hit['global']!=b)
 win=~b&L&~witness
 groups=np.where(seen[i],x[i,0],4)
 w=np.where(yy,50/yy.sum(),50/(~yy).sum())
 out={}
 for k,n in enumerate(('disjoint','nested','crossed','unresolved','missing')):
  j=groups==k
  out[n]=dict(n=int(j.sum()),repair_ref=int((j&L&~b).sum()),harm_ref=int((j&~L&b).sum()),
   repair_age=int((j&L&~D).sum()),harm_age=int((j&~L&D).sum()),
   points_ref=float(w@(j*(L.astype(int)-b))),points_age=float(w@(j*(L.astype(int)-D))),
   unique_oracle_repairs=int((j&win).sum()),unique_oracle_points=float(w@(j&win)))
 return dict(n=len(i),TWIN=ba(b),full=ba(L),groups=out,
  resolved_only=ba(np.where(groups<3,L,b)),overlap_only=ba(np.where((groups==1)|(groups==2),L,b)))
"""
base,e,b,parent=sys.argv[1:]
raw=Path(parent).read_bytes()
assert sha1(f'blob {len(raw)}\0'.encode()+raw).hexdigest()=='6fc80f2813fc62f930f06840fe2f709f323a0941'
p=raw.decode();st=p.index(" return dict(n=len(i)");en=p.index("def main():",st)
a={'__name__':'__replay__'};exec(p[:st]+HOOK+p[en:],a)
sys.argv=[parent,base,e,b]
o=StringIO()
with redirect_stdout(o):a['main']()
r=json.loads(o.getvalue());r.pop('sources');r.pop('rejected_nonstandard_close')
print(json.dumps(r,indent=2))

from pathlib import Path
from hashlib import sha1
from contextlib import redirect_stdout
from io import StringIO
import json,sys
HOOK=""" want=(7,14) if B['START']==s('2021-01-01') else (6,4)
 assert (stats['clock']['repair'],stats['clock']['harm'])==want
 L=hit['clock'].astype(bool)
 witness=(hit['reverse']!=b)|(hit['bare']!=b)|(hit['global']!=b)
 w=np.where(yy,50/yy.sum(),50/(~yy).sum())
 labels=[]
 for j in i:
  if not seen[j]:labels.append(('missing',0));continue
  if x[j,0]!=3:labels.append(('precise',0));continue
  a,z=episode(g0[j]),episode(g1[j])
  if a is None or z is None:labels.append(('open',0));continue
  assert len({*a,*z})<4
  delta=min(a[1],z[1])-max(a[0],z[0])
  if delta>0:labels.append(('certified',delta))
  else:
   assert delta==0
   labels.append(('tie_unknown',delta))
 groups=np.array([x[0] for x in labels]);margins=np.array([x[1] for x in labels])
 ret={}
 for tag in ('missing','precise','open','certified','tie_unknown'):
  sel=groups==tag
  rep=(sel&~b&L);harm=(sel&b&~L);unique=rep&~witness
  ret[tag]=dict(n=int(sel.sum()),repair=int(rep.sum()),harm=int(harm.sum()),unique=int(unique.sum()),
    unique_points=float(w@unique),margin_ge2=int((sel&(margins>=2)).sum()))
 return dict(n=len(i),groups=ret)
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

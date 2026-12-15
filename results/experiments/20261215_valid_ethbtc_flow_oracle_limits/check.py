from pathlib import Path
from hashlib import sha1
from contextlib import redirect_stdout
from io import StringIO
import json,sys
NAMES=('h1','d1')
PINS=('86df540ba245643b2ee5f46bc055c57e7e7c3036','46a16bc2995ee8cd2a1647f2a1bd1c7a3c7d6cc1')
CHECK={'h1':[(221,211),(174,208)],'d1':[(4,16),(10,13)]}
HOOK=""" assert (stats['clock']['repair'],stats['clock']['harm'])==expect
 repair=lambda x:((hit[x]!=b)&~b)
 candidate=repair('clock')
 witness=repair('reverse')|repair('bare')|repair('global')
 base=ba(b);w=np.where(yy,50/yy.sum(),50/(~yy).sum())
 wfull=np.sort(w[~b])[::-1].cumsum()
 need=int(np.searchsorted(wfull,60-base-1e-12)+1) if base<60 else 0
 result={}
 for n,sel in [('alone',candidate),('witness',witness),('all',witness|candidate),('unique',candidate&~witness)]:
  assert np.all(~b[sel])
  result[n]=dict(n=int(sel.sum()),ups=int((sel&yy).sum()),points=float(w[sel].sum()),ceiling=float(base+w[sel].sum()))
 return dict(n=len(i),ref=base,optimal_minimum_repairs=need,menus=result)
"""
base,source,parent1,parent2=sys.argv[1:]
out={}
for name,expected,parent,pin in zip(NAMES,CHECK.values(),[parent1,parent2],PINS):
 bs=Path(parent).read_bytes()
 assert sha1(f'blob {len(bs)}\0'.encode()+bs).hexdigest()==pin
 p=bs.decode()
 st=p.index(" return dict(n=len(i)")
 en=p.index("def main():",st)
 p=p[:st]+HOOK+p[en:]
 p=p.replace("out[u]=run(a,c[k],d[k])","out[u]=run(a,c[k],d[k],CHECK[0 if u.endswith('01-01') else 1])")
 p=p.replace("def run(B,c,a):","def run(B,c,a,expect):")
 s={'__name__':'__replay__','CHECK':expected}
 exec(p,s)
 stream=StringIO()
 sys.argv=[parent,base,source]
 with redirect_stdout(stream):s['main']()
 o=json.loads(stream.getvalue());o.pop('sources');o.pop('rejected_nonstandard_close')
 out[name]=o
print(json.dumps(out,indent=2))

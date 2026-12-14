from pathlib import Path
from collections import Counter
import hashlib,json,sys,datetime as dt
c=Path(sys.argv[1]); b=(c/'manifest.json').read_bytes(); m=json.loads(b); assert len(m)==381 and hashlib.sha256(b).hexdigest()=='05f35658a9b5e77d65f235c439135b707a46dd7f805403d36e69b34822545bf2'
raw=set()
for k,x in m.items():
 p=c/(k+'.json')
 if p.exists():
   assert x['valid'] and hashlib.sha256(p.read_bytes()).hexdigest()==x['sha256']
   raw.add(k)
assert len(raw)==279
hours=(1,7,13,19)
out={}
for y in (2019,2020,2021):
 for name in ['raw','theoretical']:
  C=Counter(); absent=Counter(); months=set(); wd=Counter()
  for mo in range(1,13):
   for da in (4,14,24):
    keys={h:f'{y}{mo:02d}{da:02d}T{h:02d}' for h in hours}
    missing=[h for h,k in keys.items() if not (k in raw or (name=='theoretical' and k not in m))]
    n=4-len(missing); C[n]+=1
    if n==3:absent[missing[0]]+=1
    if n==4:
     months.add(mo);wd[dt.date(y,mo,da).strftime('%a')]+=1
  out[f'{y}:{name}']=dict(coverage=C,three_missing=absent,strict_months=len(months),strict_weekdays=wd)
print(json.dumps(dict(manifest_sha=hashlib.sha256(b).hexdigest(),results=out),indent=2))

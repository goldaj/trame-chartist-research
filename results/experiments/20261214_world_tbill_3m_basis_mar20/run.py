import sys, csv, re, json, hashlib
from pathlib import Path
assert len(sys.argv)==4
def rate(path,k):
 with Path(path).open() as f:return {r['date']:r[k] for r in csv.DictReader(f) if r['date'].startswith('2020-03-')}
def vol(path):
 v={k:x for k,x in re.findall(r'#?(2020-03-\d\d)\|\s*([-0-9.]+)',Path(path).read_text())}
 assert len(v)==22
 canon=''.join(f'{k},{x}\n' for k,x in sorted(v.items()))
 return v,hashlib.sha256(canon.encode()).hexdigest()
import collections,statistics
def val(s):return None if s=='.' else round(100*float(s))
v,w=[vol(x) for x in sys.argv[2:]]
a,b=[{k:val(x) for k,x in q[0].items()} for q in (v,w)]
assert a.keys()==b.keys()
delta=collections.Counter(b[k]-a[k] for k in a if a[k] is not None and b[k] is not None)
out={'rows':len(a),'bill_pair':sum(delta.values()),'bp_DGS3MO_minus_DTB3':dict(delta),'sha':[v[1],w[1]],'cells':{}}
def sign(x):return (x>0)-(x<0)
for k in ('DCPF3M','DCPN3M','RIFSPPAAAD90NB'):
 r=rate(sys.argv[1],k);assert r.keys()==a.keys()
 pairs=[(sign(val(x)-a[t]),sign(val(x)-b[t])) for t,x in r.items() if val(x) is not None and a[t] is not None and b[t] is not None]
 out['cells'][k]={'pairs':len(pairs),'strict_opposition':sum(x*y<0 for x,y in pairs),'neutral_change':sum((x==0)!=(y==0) for x,y in pairs)}
diff=[b[k]-(365./360.)*a[k]/(1-(a[k]/10000)*90/360) for k in a if a[k] is not None and b[k] is not None]
out['conversion_residue_bp']={'min':min(diff),'median':statistics.median(diff),'max':max(diff),'abs_above_one':sum(abs(x)>1 for x in diff)}
print(json.dumps(out))

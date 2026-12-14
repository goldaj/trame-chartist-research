import sys, csv, re, json, hashlib
from pathlib import Path
assert len(sys.argv)==5
def rate(path,k):
 with Path(path).open() as f:return {r['date']:r[k]!='.' for r in csv.DictReader(f) if r['date'].startswith('2021-12-')}
def vol(path):
 v={k:x for k,x in re.findall(r'#?(2021-12-\d\d)\|\s*([0-9]+|\.)',Path(path).read_text())}
 assert len(v)==23
 canon=''.join(f'{k},{x}\n' for k,x in sorted(v.items()))
 return v,hashlib.sha256(canon.encode()).hexdigest()
aa=[rate(sys.argv[1],'RIFSPPFAAD30NB'),rate(sys.argv[2],'DCPF3M')]
vv=[vol(sys.argv[3]),vol(sys.argv[4])]
assert aa[0].keys()==aa[1].keys()==vv[0][0].keys()==vv[1][0].keys()
o={'n':len(aa[0]),'sha':[h for _,h in vv],'cells':{}}
for i,r in enumerate(aa):
 for j,(v,_) in enumerate(vv):
  d={}
  for k,p in r.items():
   q='no_volume_reported' if v[k]=='.' else ('zero' if int(v[k])==0 else 'positive')
   d.setdefault(q,[0,0])[int(p)]+=1
  o['cells'][f'{i}_{j}']=d
print(json.dumps(o))

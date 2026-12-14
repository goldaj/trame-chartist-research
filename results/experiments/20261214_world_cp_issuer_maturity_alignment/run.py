import csv, hashlib, json, sys
from pathlib import Path
pins=['cc0e0f10de718d6235ffdb1ae8ea4e5d2df6387d72837da9b34c4513f0fdcdb8','a5dd930f45cbdc8bb82392722f36228b61daf5152946eb6bfadb7ac6b4e13427']
D=[]
for file,sha in zip(sys.argv[1:],pins,strict=True):
 f=Path(file)
 assert hashlib.sha256(f.read_bytes()).hexdigest()==sha
 d=dict((a,b) for a,*b in list(csv.reader(f.open()))[1:])
 assert len(d)==1305 and all('2017-01-01'<=v<'2022-01-01' for v in d)
 D.append(d)
assert D[0].keys()==D[1].keys()
def sign(a):return (a>0)-(a<0)
out={}
for i,name in enumerate(['AA financier','AA non financier','AA adossé à des actifs']):
 n={'pair':0,'absent_both':0,'asynchronous':0,'asynchronous_by_year':{},'max_asynchronous_run':0,'stale_flip_vs_prior_pair':0,'stale_equal_vs_prior_pair':0}
 last=[None,None];prev=None;run=0
 for t in sorted(D[0]):
  x=[None if d[t][i]=='.' else round(100*float(d[t][i])) for d in D]
  if all(v is None for v in x): n['absent_both']+=1; continue
  for j,v in enumerate(x):
   if v is not None:last[j]=v
  if None not in x:
   n['pair']+=1;prev=sign(x[1]-x[0]);run=0
  else:
   n['asynchronous']+=1;run+=1
   n['max_asynchronous_run']=max(n['max_asynchronous_run'],run)
   year=t[:4];n['asynchronous_by_year'][year]=n['asynchronous_by_year'].get(year,0)+1
   if prev is not None and None not in last:
    n['stale_flip_vs_prior_pair' if sign(last[1]-last[0])!=prev else 'stale_equal_vs_prior_pair']+=1
 out[name]=n
print(json.dumps(out,indent=2,ensure_ascii=False))

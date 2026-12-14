import sys,csv,hashlib,json
from pathlib import Path
pins=['84132af67d32bf12e62c370d3e88429fef90d6de82c3e2f17596dcda704fca02','1e3016ca9fa8cc0e5b51e981d0fabd8ab3bf9e4baab0e810187059c0be0a064d']
T=[]
for arg,sha in zip(sys.argv[1:],pins,strict=True):
 f=Path(arg);assert hashlib.sha256(f.read_bytes()).hexdigest()==sha
 r=[(k,v) for k,v in csv.reader(f.open())]
 assert r==sorted(r) and len({k for k,_ in r})==len(r)
 assert all('2017-01-01'<=k<'2022-01-01' for k,v in r)
 T.append(dict(r))
D=sorted(set(T[0])&set(T[1]))
pos=[{d:j for j,d in enumerate(t)} for t in T]
out={}
for name,dates in [('all',D),('pre_notice',[d for d in D if d<'2021-07-30']),('from_notice',[d for d in D if d>='2021-07-30'])]:
 valid=0;counts=[0,0,0,0];run=[0,0];mx=[0,0]
 for a,b in zip(dates,dates[1:]):
  if not all(p[b]==p[a]+1 for p in pos):
   run=[0,0];continue
  valid+=1;x,y=(t[a]==t[b] for t in T);counts[x+2*y]+=1
  for i,same in enumerate((x,y)):
   run[i]=run[i]+1 if same else 0;mx[i]=max(mx[i],run[i])
 out[name]=dict(common=len(dates),transitions=valid,counts=dict(zip(['neither','vxtlt_only','vix_only','both'],counts)),max_transition_run=mx,paired_transitions_lost_if_drop_any_repeat=sum(counts[1:]))
print(json.dumps(out))

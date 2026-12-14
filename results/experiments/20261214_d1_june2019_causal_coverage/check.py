from datetime import datetime,timezone
from collections import defaultdict, Counter
from pathlib import Path
import hashlib,sys,gzip,csv,json
R,B=map(Path,sys.argv[1:]);H=3600
assert hashlib.sha256(R.read_bytes()).hexdigest()=="af66b1588877c9b0081853f03ad0c8af0aac6c03a1c92ff0b57054e689bf0b5a"
assert hashlib.sha256(B.read_bytes()).hexdigest()=="0398e6c1e3989710b5354a32f1da76c6db47cc965e6c0d34a40578f799665e8c"
D=json.loads(R.read_bytes()); assert len(D)==720
def d(a):return int(datetime.fromisoformat(a).replace(tzinfo=timezone.utc).timestamp())
a,b=d('2019-06-01'),d('2019-07-01')
E={r[0]//1000 for r in D if r[0]%3600000==0}
V={r[0]//1000 for r in D if r[0]%3600000==0 and r[6]-r[0]==3599999}
assert E==set(range(a,b,H)) and len(V)==719
M=defaultdict(list)
with gzip.open(B,'rt') as f:
 for r in csv.DictReader(f):
  t=int(datetime.fromisoformat(r['datetime_utc']).timestamp())
  if not a-25*H<=t<b:continue
  M[t-t%H].append(t)
btc={k for k,L in M.items() if L==list(range(k,k+H,60))}
def score(margin):
 out=Counter();new=[]
 for t in range(a,b,24*H):
  W=set(range(t-(24+margin)*H,t-margin*H,H));assert len(W)==24
  y=W<=btc; e=W<=V;u=W<=E
  out.update(dict(origins=1,bitstamp=y,eth=e,paired=y and e,unsafe_paired=y and u))
  if u and y and not e:new.append(datetime.fromtimestamp(t,timezone.utc).isoformat())
 return dict(out,rejected_false_windows=new)
print(json.dumps({'strict_1h':score(1),'naive_0h_timing_control':score(0)}))

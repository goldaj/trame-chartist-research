import sys,json,hashlib
from pathlib import Path
from datetime import date
def read(n,h):
 f=Path(sys.argv[n]);assert hashlib.sha256(f.read_bytes()).hexdigest()==h
 pairs=[(date.fromisoformat(x),float(y)) for line in f.read_text().splitlines() for x,y in [line.split(',')]]
 assert all('2017-01-01'<=str(k)<'2022-01-01' and v>0 for k,v in pairs) and all(a[0]<b[0] for a,b in zip(pairs,pairs[1:]))
 return dict(pairs)
a=read(1,'84132af67d32bf12e62c370d3e88429fef90d6de82c3e2f17596dcda704fca02')
b=read(2,'1e3016ca9fa8cc0e5b51e981d0fabd8ab3bf9e4baab0e810187059c0be0a064d')
d=sorted(a.keys()&b.keys()); u=sorted(a.keys()|b.keys()); adjacent=set(zip(u,u[1:]));out={'a':len(a),'b':len(b),'common':len(d),'union':len(u),'longest_gap':0,'skipped_on_union':0,'by_gap':{},'by_year':{}}
for i,j in zip(d,d[1:]):
 gap=(j-i).days; da=a[j]-a[i];db=b[j]-b[i]; strict=(i,j) in adjacent; out['longest_gap']=max(out['longest_gap'],gap)
 out['skipped_on_union']+=not strict
 for m,k in [('by_gap','one' if gap==1 else 'several'),('by_year',j.year)]:
  g=out[m].setdefault(k,dict(naive=0,strict=0,strict_opposite=0,strict_zero=0));g['naive']+=1;g['strict']+=strict;g['strict_opposite']+=strict and da*db<0;g['strict_zero']+=strict and da*db==0
print(json.dumps(out))

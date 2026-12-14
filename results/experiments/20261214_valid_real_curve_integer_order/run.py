from pathlib import Path
import xml.etree.ElementTree as ET
from datetime import date
from decimal import Decimal
import sys,hashlib,json
import numpy as np
NS='http://schemas.microsoft.com/ado/2007/08/dataservices'
go=['116ac7bd9d93fceaa6dd2a671d069a4c8d67e7f08e75966cebea12c4da253268','ced2a83af9ec7767e341628f857c45d30797662460b9ff614afe911c35451004']
rows={}
for p,y,h in zip(map(Path,sys.argv[1:]),(2020,2021),go):
 assert hashlib.sha256(p.read_bytes()).hexdigest()==h
 for q in ET.parse(p).getroot().iter():
  if not q.tag.endswith('}properties'):continue
  t=date.fromisoformat(q.findtext('{'+NS+'}NEW_DATE')[:10])
  assert t.year==y
  if t>=date(2021,12,6):continue
  v=[q.findtext('{'+NS+'}TC_'+str(m)+'YEAR') for m in (5,7,10,20,30)]
  if not all(v):continue
  a=[Decimal(z)*100 for z in v];assert all(x==int(x) for x in a)
  assert t not in rows;rows[t]=list(map(int,a))
R=np.diff(np.array([rows[k] for k in sorted(rows)]),axis=0)

from itertools import permutations
from collections import Counter
P=list(permutations(range(5)))
def run(q,r):
 box=[(int(x)-r,int(x)+r) for x in q]
 def greedy(p):
    z=min(q)-r-1
    for i in p:
     lo,hi=box[i];z=max(z+1,lo)
     if z>hi:return False
    return True
 def pairs(p):
    return all(box[i][0]<box[j][1] for n,i in enumerate(p) for j in p[n+1:])
 g={p for p in P if greedy(p)}
 m={p for p in P if pairs(p)}
 assert g<=m
 possible={j for j in range(5) if box[j][1]>max(box[i][0] for i in range(5) if i!=j)}
 guaranteed={j for j in range(5) if box[j][0]>max(box[i][1] for i in range(5) if i!=j)}
 assert len(guaranteed)<=1 and guaranteed<=possible
 return dict(has_order=bool(g),no_order_but_possible_top=bool(possible) and not g,
    unique_possible_top=len(possible)==1,any_possible_top=bool(possible),guaranteed_top=bool(guaranteed),
    signed10_possible=2 in possible,signed10_guaranteed=2 in guaranteed,
    orders=len(g),pairwise_orders=len(m),extra=len(m-g),when_extra=bool(m-g),not_full_unique=len(g)!=1)
out={}
for r in (0,1,2):
 c=Counter()
 for q in R:c.update(run(q,r))
 if r==0:assert c['extra']==0 and c['orders']==c['has_order']
 out[str(r)]=c
print(json.dumps(dict(dates=len(rows),differences=len(R),results=out),indent=2))

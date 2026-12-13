import csv, hashlib, io, itertools, json, pathlib, sys, zipfile
from datetime import datetime, timezone
from collections import Counter
def transition(prev,p,n):
    if not p or not n:
        last=int(bool(p))
        return [(last,int(prev!=last))]
    opposite=1-prev
    other_count=n if prev else p
    rows=[(prev,2),(opposite,1)]
    if other_count>=2:
        rows.append((opposite,2))
    return rows
for width in range(1,8):
  for p in range(width+1):
    for prev in (0,1):
      vals=set()
      for a in itertools.product((0,1),repeat=width):
        if sum(a)==p:
          vals.add((a[-1], min(2,sum(x!=y for x,y in zip((prev,)+a,a)))))
      assert vals==set(transition(prev,p,width-p))
def extend(states,p,n):
  return {(e,min(2,c+v)) for z,c in states for e,v in transition(z,p,n)}
def classify(states):
  vals={c==2 for _,c in states}
  return ('yes' if True in vals else 'no') if len(vals)==1 else 'unknown'
q=pathlib.Path(sys.argv[1])
start_ms=int(datetime.fromisoformat(sys.argv[2]).replace(tzinfo=timezone.utc).timestamp()*1000)
digest=hashlib.sha256(q.read_bytes()).hexdigest()
assert digest==pathlib.Path(str(q)+'.CHECKSUM').read_text().split()[0]
count=Counter();prev=None;last_id=None;last_ms=None
with zipfile.ZipFile(q) as z, z.open(z.namelist()[0]) as stream:
  rows=csv.reader(io.TextIOWrapper(stream))
  for sec,grp in itertools.groupby(rows,key=lambda a:int(a[4])//1000):
    start=prev; true=0;po=ne=0; pool={(prev,0)} if prev is not None else set()
    for ms,g in itertools.groupby(grp,key=lambda a:int(a[4])):
      assert start_ms<=ms<start_ms+86400000 and (last_ms is None or ms>last_ms)
      last_ms=ms; p=n=0
      for a in g:
        j=int(a[0]); assert last_id is None or j==last_id+1
        last_id=j
        assert a[5] in ('True','False')
        k=int(a[5]=='False')
        if prev is not None and prev!=k: true+=1
        prev=k;p+=k;n+=1-k
      if start is not None: pool=extend(pool,p,n)
      po+=p;ne+=n
    count['trades']+=po+ne
    if start is None: continue
    a=classify(extend({(start,0)},po,ne))
    b=classify(pool)
    assert a=='unknown' or a==b
    assert b=='unknown' or (b=='yes')==(true>=2)
    count['seconds']+=1
    count['sec_'+a]+=1
    count['ms_'+b]+=1
    count['resolved_'+b]+=int(a=='unknown' and b!='unknown')
print(json.dumps({'sha256':digest,**count},sort_keys=True))

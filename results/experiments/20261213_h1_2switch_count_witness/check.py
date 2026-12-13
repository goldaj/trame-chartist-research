import csv, hashlib, io, itertools, json, pathlib, sys, zipfile
from collections import defaultdict
from datetime import datetime, timezone
from math import floor
def capture(p,d):
    q=pathlib.Path(p); sha=hashlib.sha256(q.read_bytes()).hexdigest()
    assert sha==pathlib.Path(str(q)+'.CHECKSUM').read_text().split()[0]
    t0=int(datetime.fromisoformat(d).replace(tzinfo=timezone.utc).timestamp())
    out=[]; prev=None; lastid=None; lastsec=None
    with zipfile.ZipFile(q) as z, z.open(z.namelist()[0]) as stream:
      for sec,g in itertools.groupby(csv.reader(io.TextIOWrapper(stream)),key=lambda a:int(a[4])//1000):
        assert t0<=sec<t0+86400 and (lastsec is None or sec>lastsec)
        lastsec=sec
        n=pos=s=0; origin=prev
        for a in g:
          j=int(a[0]); assert lastid is None or j==lastid+1
          lastid=j; assert a[5] in ('False','True')
          x=int(a[5]=='False')
          s+=int(prev is not None and x!=prev)
          prev=x; n+=1;pos+=x
        if origin is not None:
          opp=n-pos if origin else pos
          keys=((),(n.bit_length()-1,), (n.bit_length()-1,0<pos<n), (n.bit_length()-1,0<pos<n,min(4,(4*opp)//n)))
          out.append((keys,int(s>=2)))
    return sha,out
tables=[defaultdict(lambda:[0,0]) for _ in range(4)]
dates=['2021-11-01','2021-11-08','2021-11-22']
def check(t):
    z=len(t); ph=sum(y for _,y in t); assert 0<ph<z
    metrics=[]
    for arm in range(4):
      hits=[0,0]; loss=0; counts=[0,0]
      for keys,y in t:
        j=arm
        while keys[j] not in tables[j]: j-=1
        n,k=tables[j][keys[j]]
        p=(k+1)/(n+2)
        hits[y]+=int((p>.5)==bool(y));loss+=(p-y)**2
        counts[y]+=1
      metrics.append({'ba':sum(h/n for h,n in zip(hits,counts))/2,'brier':loss/z})
    return dict(n=z,positives=ph,ambiguous_without_order=sum(k[2][1] for k,_ in t),metrics=metrics)
for idx,(p,d) in enumerate(zip(sys.argv[1:],dates)):
    sha,t=capture(p,d)
    if idx==0:
      for keys,y in t:
       for j,k in enumerate(keys):
        v=tables[j][k];v[0]+=1;v[1]+=y
    print(json.dumps({'date':d,'sha':sha,**check(t)}))

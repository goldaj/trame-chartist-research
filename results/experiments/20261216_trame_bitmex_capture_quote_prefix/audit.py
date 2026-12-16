import csv, io, json, itertools, pathlib, zlib, hashlib, sys, re, datetime, statistics
from decimal import Decimal
def e(a,b):
 return (b[1] if b[0]>=a[0] else 0)-(a[1] if b[0]<=a[0] else 0)-(b[3] if b[2]<=a[2] else 0)+(a[3] if b[2]>=a[2] else 0)
out={}
for f in sorted(pathlib.Path(sys.argv[1]).glob('tardis-*.gz')):
 y=int(f.stem.split('-')[-1]);assert y in (2019,2020,2021)
 raw=f.read_bytes();assert len(raw)==262144
 m=re.search(r'content-range:\s*bytes 0-262143/(\d+)',f.with_suffix('.headers').read_text(),re.I);assert m
 raw2=zlib.decompressobj(31).decompress(raw,4_000_000);assert len(raw2)<4_000_000
 r=list(csv.DictReader(io.StringIO(raw2[:raw2.rindex(b'\n')+1].decode())))
 assert all(z['symbol']=='XBTUSD' and z['exchange']=='bitmex' for z in r)
 t=[int(z['timestamp']) for z in r];l=[int(z['local_timestamp']) for z in r]; D=lambda x:datetime.datetime.fromtimestamp(x/1e6,datetime.timezone.utc).date().isoformat()
 assert all(D(x)==f'{y}-11-01' for x in l)
 def q(z):
  a,b,c,d=map(Decimal,[z['bid_price'],z['bid_amount'],z['ask_price'],z['ask_amount']]);return (a,b,c,d) if 0<a<=c and b>=0 and d>=0 else None
 g=[list(v) for _,v in itertools.groupby(r,lambda z:z['timestamp'])]
 counts={'tied_groups':0,'anchors_ok':0,'same_local_in_tie':0,'ambiguous_without_capture':0,'opposite_without_capture':0,'observed_in_exact_interval':0}
 for i,h in enumerate(g):
  if len(h)<2:continue
  counts['tied_groups']+=1
  counts['same_local_in_tie']+= int(len(set(z['local_timestamp'] for z in h))<len(h))
  if not (0<i<len(g)-1 and len(g[i-1])==len(g[i+1])==1 and len(h)<=6):continue
  a,b=q(g[i-1][0]),q(g[i+1][0]);k=[q(z) for z in h]
  if a is None or b is None or None in k:continue
  counts['anchors_ok']+=1
  def total(k):
   path=(a,)+tuple(k)+(b,);return sum(e(a,b) for a,b in zip(path,path[1:]))
  v=total(k);vals=[total(o) for o in set(itertools.permutations(k))];lo,hi=min(vals),max(vals)
  counts['ambiguous_without_capture']+=lo!=hi;counts['opposite_without_capture']+=lo<0<hi
  counts['observed_in_exact_interval']+=lo<=v<=hi
 delay=sorted(a-b for a,b in zip(l,t))
 out[y]={'hash':hashlib.sha256(raw).hexdigest(),'object_bytes':int(m[1]),'rows':len(r),'local_span_s':(l[-1]-l[0])/1e6,'exchange_backward_adjacent':sum(a>b for a,b in zip(t,t[1:])),'exact_clock_equal':sum(a==b for a,b in zip(l,t)),'different_clock':sum(a!=b for a,b in zip(l,t)),'local_backward_adjacent':sum(a>b for a,b in zip(l,l[1:])),'event_to_capture_median_ms':statistics.median(delay)/1e3,'event_to_capture_p95_ms':delay[int(.95*(len(delay)-1))]/1e3,**counts}
print(json.dumps(out,indent=2,sort_keys=True))

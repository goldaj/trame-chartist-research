import csv,hashlib,json,re,sys
from pathlib import Path
F=[Path(x) for x in sys.argv[1:]]
assert len(F)==6
D={r['release_date'] for r in csv.DictReader(F[0].open())}
U=[]
out={}
for f in F[1:]:
 b=f.read_bytes();s=b.decode('utf-8')
 q=re.search(r'<select[^>]+id="form_selected_vintage_dates"[^>]*>(.*?)</select>',s,re.S)
 assert q
 L=re.findall(r'<option[^>]+value="(2020-\d\d-\d\d)"',q.group(1))
 assert len(set(L))==len(L)
 P=set(L);U.append(P)
 out[f.stem]=dict(count=len(P),missing=sorted(D-P),extra=sorted(P-D),sha256=hashlib.sha256(b).hexdigest())
print(json.dumps(dict(package=len(D),common=len(set.intersection(*U)),union=len(set.union(*U)),series=out)))

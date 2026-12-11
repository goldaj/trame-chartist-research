import hashlib,json,re,sys
from pathlib import Path
src=Path(sys.argv[1]).read_bytes()
t=src.decode()
btc=re.search(r'"url":"https://johoe\.jochen-hoenicke\.de/queue/2/".*?"ranges":\s*(\[[^\]]+\])',t,re.S)
bands=json.loads(btc[1]);assert len(bands)==58 and sorted(set(bands))==bands
assert 'var byindex = [ 0, 2, 1 ];' in t and '"sizeunit":"vMB"' in btc[0]
rows=[]
for path in sys.argv[2:]:
 b=Path(path).read_bytes();m=re.fullmatch(r'call\((.*)\);?\s*',b.decode(),re.S);p=json.loads(m[1])
 a={}
 for x in [40,100]:
  k=bands.index(x);v=[sum(u[k:])/sum(u) for _,n,u,f in p if sum(u)]
  a[str(x)]=dict(index=k,min=min(v),max=max(v))
 rows.append(dict(input_sha256=hashlib.sha256(b).hexdigest(),five_minute_rows=len(p),fractions=a))
print(json.dumps(dict(deployed_sha256=hashlib.sha256(src).hexdigest(),bands=len(bands),windows=rows),indent=2))

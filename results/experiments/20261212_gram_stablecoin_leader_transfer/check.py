from pathlib import Path
from urllib.request import urlopen
from urllib.error import URLError
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha256
from datetime import datetime,timezone
from decimal import Decimal as D
from collections import Counter
import json,sys,io,zipfile,csv
out=Path(sys.argv[1]);out.mkdir(exist_ok=True)
pairs=("USDCUSDT","BUSDUSDT","TUSDUSDT"); h=3_600_000
utc=lambda s:int(datetime.fromisoformat(s).replace(tzinfo=timezone.utc).timestamp())*1000

archive_pin={"BUSDUSDT":"d745f40dadfd83378e96c1b0767497ccca468a46a648ef89f6a2df131d1d2c91",
     "USDCUSDT":"31aad0eb04dc26dabf90616d5e56d0f32ad0a036977b49b5dba696ec67b0f1d0",
     "TUSDUSDT":"1ed32aad0b2dcd140eec9064847f104059c53648c63ce041d7e7f01e08c320d7"}
monitor_pin={"BUSDUSDT":"4abeb155f0219895d59579a2a34a96af8d68c94353cd5b6fdd11110790434b41","TUSDUSDT":"837ad135fca731cc9a03ba21b335c805289021ab85c6363fc155642257194ec0","USDCUSDT":"01a9f538cddc63f43b75dd196cdfc6890bc4380daa3c88fd943b58b607ead167"}
def get(pair,month,lo,hi):
    frozen=archive_pin[pair] if month=="2020-03" else monitor_pin[pair]
    name=f"{pair}-1h-{month}.zip"; u=f"https://data.binance.vision/data/spot/monthly/klines/{pair}/1h/{name}"
    try:
        if (out/name).is_file():
            expected=frozen;raw=(out/name).read_bytes()
        else:
            with urlopen(u+".CHECKSUM",timeout=8) as f:
                expected=f.read(1024).decode().split()[0]
            with urlopen(u,timeout=8) as f:
                raw=f.read(1000001)
            assert expected==frozen
    except URLError as e:
        return pair,{"error":type(e).__name__,"status":getattr(e,"code",None)},{}
    assert len(raw)<=1000000 and sha256(raw).hexdigest()==expected
    (out/name).write_bytes(raw)
    with zipfile.ZipFile(io.BytesIO(raw)) as z:
        names=z.namelist();assert names==[name.replace(".zip",".csv")]
        assert z.getinfo(names[0]).file_size<1000000
        rows=list(csv.reader(io.StringIO(z.read(names[0]).decode())))
    x={}; seen=set(); quarantined=[]
    for r in rows:
        a,b=int(r[0]),int(r[6]); assert a%h==0 and lo<=a<hi and a not in seen
        seen.add(a)
        if b!=a+h-1:
            quarantined.append([datetime.fromtimestamp(a/1000,timezone.utc).isoformat(),b-a]);continue
        if int(r[8]) and D(r[5])>0:
            x[b+1]=D(r[4]);assert x[b+1]>0
    return pair,{"sha":expected,"bars":len(seen),"traded":len(x),"quarantine":quarantined,"missing":[datetime.fromtimestamp(a/1000,timezone.utc).isoformat() for a in range(lo,hi,h) if a not in seen]},x
def lead(x):
    v=max(x)
    return x.index(v) if x.count(v)==1 else None
def emit(path):
    word=[]
    for symbol in path:
        if symbol is None:word=[];continue
        if word and symbol==word[-1]:continue
        if symbol in word:
            yield ("two" if len(word)==2 else "tour" if symbol==word[0] else "inner",tuple(word+[symbol]))
            word=[symbol]
        else:
            word.append(symbol)
assert list(emit([0,1,2,0]))==[("tour",(0,1,2,0))]
assert list(emit([0,2,1,0]))==[("tour",(0,2,1,0))]
assert list(emit([0,1,1,None,0]))==[]
from itertools import product
for vals in product(range(95,102), repeat=3):
    for k in (3,17,100,1001):
        assert lead(list(vals))==lead([v*k for v in vals])
for month,end in [("2020-03","2020-04-01"),("2021-12","2022-01-01")]:
    lo=utc(month+"-01");hi=utc(end)
    with ThreadPoolExecutor(max_workers=2) as pool:
        result=list(pool.map(lambda p:get(p,month,lo,hi),pairs))
    data=[x for _,m,x in result]
    assert all(data)
    L=[]; counters=Counter()
    for t in range(lo+h,min(hi+h,utc('2022-01-01')),h):
        if any(t not in x for x in data):
            L.append(None);counters["missing"]+=1;continue
        a=lead([x[t] for x in data])
        L.append(a);counters["tie" if a is None else "unique"]+=1
    summary=Counter(k for k,t in emit(L))
    equiv={};sizes={}
    for k,t in emit(L):
        equiv.setdefault(tuple(sorted(t)),set()).add(t)
        sizes.setdefault(len(t),set()).add(t)
    tours=Counter("positive" if (t[1]-t[0])%3==1 else "negative" for k,t in emit(L) if k=="tour")
    print(json.dumps(dict(month=month,metadata=counters,closures=summary,tours=tours,
             detailed_vocab=sum(map(len,equiv.values())),unordered_vocab=len(equiv),size_vocab=len(sizes),
             ambiguous_bags=sum(len(v)>1 for v in equiv.values())),sort_keys=True))

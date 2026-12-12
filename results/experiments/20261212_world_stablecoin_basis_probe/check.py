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
pairs=("USDCUSDT","BUSDUSDT","TUSDUSDT"); month="2020-03"; h=3_600_000
utc=lambda s:int(datetime.fromisoformat(s).replace(tzinfo=timezone.utc).timestamp())*1000
lo=utc("2020-03-01");hi=utc("2020-04-01")
pin={"BUSDUSDT":"d745f40dadfd83378e96c1b0767497ccca468a46a648ef89f6a2df131d1d2c91",
     "USDCUSDT":"31aad0eb04dc26dabf90616d5e56d0f32ad0a036977b49b5dba696ec67b0f1d0",
     "TUSDUSDT":"1ed32aad0b2dcd140eec9064847f104059c53648c63ce041d7e7f01e08c320d7"}
def get(pair):
    name=f"{pair}-1h-{month}.zip"; u=f"https://data.binance.vision/data/spot/monthly/klines/{pair}/1h/{name}"
    try:
        if (out/name).is_file():
            expected=pin[pair];raw=(out/name).read_bytes()
        else:
            with urlopen(u+".CHECKSUM",timeout=8) as f:
                expected=f.read(1024).decode().split()[0]
            with urlopen(u,timeout=8) as f:
                raw=f.read(1000001)
            assert expected==pin[pair]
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
with ThreadPoolExecutor(max_workers=2) as pool:
    obtained=list(pool.map(get,pairs))
meta={p:m for p,m,x in obtained};data=[x for p,m,x in obtained]
joined=sorted(set.intersection(*(set(x) for x in data)))
c=Counter()
for t in joined:
    a=[x[t] for x in data]
    bands=[(v>D("1.0005"))-(v<D(".9995")) for v in a]
    c["same_band" if len(set(bands))==1 else "discordant_band"]+=1
    if all(t-h in x for x in data):
        s=[(x[t]>x[t-h])-(x[t]<x[t-h]) for x in data]
        c["transitions"]+=1
        c["common_move"]+=all(y==s[0] for y in s) and s[0]!=0
        c["rotation"]+=min(s)<0<max(s)
print(json.dumps(dict(meta=meta,joined=len(joined),summary=c),sort_keys=True))

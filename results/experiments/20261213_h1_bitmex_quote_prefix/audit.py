import csv, io, json, re, sys, zlib
from decimal import Decimal
from hashlib import sha256
from pathlib import Path
p=Path(sys.argv[1]);out={}
for d in ('20161108','20191108','20211108'):
    f=p/f'{d}.gz';h=(p/f'{d}.headers').read_text()
    total=re.search(r'content-range:\s*bytes 0-131071/(\d+)',h,re.I)
    assert total and re.search(r'HTTP/\S+ 206\b',h)
    data=f.read_bytes();assert len(data)==131072
    raw=zlib.decompressobj(31).decompress(data,4_000_000)
    assert 0<len(raw)<4_000_000
    cs=list(csv.reader(io.StringIO(raw[:raw.rindex(b'\n')+1].decode())))
    assert cs[0]==['timestamp','symbol','bidSize','bidPrice','askPrice','askSize']
    assert all(len(r)==6 for r in cs[1:])
    rows=[r for r in cs[1:] if r[1]=='XBTUSD']
    names=[r[1] for r in cs[1:]]
    switches=sum(a!=b for a,b in zip(names,names[1:]))
    prefix_shape=dict(symbols=len(set(names)),symbol_runs=switches+1,alphabetic=all(a<=b for a,b in zip(names,names[1:])),backwards_across_symbols=sum(a[0]>b[0] for a,b in zip(cs[1:],cs[2:])))
    if not rows:
        out[d]=dict(archive_bytes=int(total[1]),prefix_sha256=sha256(data).hexdigest(),all_rows=len(cs)-1,xbtusd=0,**prefix_shape)
        continue
    t=[r[0] for r in rows]
    day=f'{d[:4]}-{d[4:6]}-{d[6:]}'
    assert all(re.fullmatch(day+r'D\d\d:\d\d:\d\d\.\d{9}',e) for e in t)
    delta=lambda s:int(s[11:13])*3600+int(s[14:16])*60+int(s[17:19])+int(s[20:])/1e9
    ordered=[delta(k) for k in t]
    regular=zero=cross=locked=badsize=seen=hundred=0
    for _,_,bs,b,ask,az in rows:
        try:
            a,c=Decimal(b),Decimal(ask);sz=(Decimal(bs),Decimal(az))
        except Exception:
            zero+=1;continue
        if not (a>0 and c>0):zero+=1;continue
        if c<a:cross+=1
        elif c==a:locked+=1
        else:regular+=1
        for n in sz:
            if n<0 or int(n)!=n:badsize+=1
            if n>0:
                seen+=1
                hundred+=int(n%100==0)
    out[d]=dict(archive_bytes=int(total[1]),prefix_sha256=sha256(data).hexdigest(),
      all_rows=len(cs)-1,xbtusd=len(rows),same_timestamp=sum(a==b for a,b in zip(t,t[1:])),
      backwards=sum(a>b for a,b in zip(t,t[1:])),apparent_span_s=round(max(ordered)-min(ordered),3),
      positive_spread=regular,locked=locked,crossed=cross,missing_sides=zero,bad_size=badsize,
      positive_sizes=seen,size_multiple_100=hundred,**prefix_shape)
print(json.dumps(out,indent=2))

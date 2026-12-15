import datetime as dt, json, hashlib, lzma, struct, subprocess, sys
from pathlib import Path
from collections import Counter
root=Path(sys.argv[1]);root.mkdir(parents=True,exist_ok=True)
source='https://datafeed.dukascopy.com/datafeed/XAGUSD'
days=['2021-01-03','2021-01-04','2021-01-05','2021-07-06','2021-07-07']
layout=struct.Struct('>5If')
def parse(b):
    de=lzma.LZMADecompressor()
    raw=de.decompress(b,max_length=layout.size*1440+1)
    assert de.eof and len(raw)%layout.size==0 and len(raw)<=layout.size*1440
    z={}
    for s,o,c,l,h,v in layout.iter_unpack(raw):
        assert s%60==0 and 0<=s<86400 and s not in z
        assert 0<l<=min(o,c)<=max(o,c)<=h and 0<=v<float('inf')
        assert not z or s>next(reversed(z))
        z[s]=(o,c,l,h)
    return z
out={}
for d in days:
    date=dt.date.fromisoformat(d)
    R={};series={}
    for side in ('BID','ASK'):
        p=root/f'{d}-{side}.bi5'
        url=f'{source}/{date.year}/{date.month-1:02d}/{date.day:02d}/{side}_candles_min_1.bi5'
        if not p.exists():
            g=p.with_suffix('.partial')
            result=subprocess.run(['curl','-sSL','--max-time','4','--max-filesize','500000','-o',str(g),'-w','%{http_code}',url],capture_output=True,text=True)
            http=result.stdout[-3:]
            if not (result.returncode==0 and http=='200'):
                R[side]=dict(http=http,exit=result.returncode,usable=False);continue
            g.replace(p)
        b=p.read_bytes()
        if not b:
            R[side]=dict(bytes=0,usable=False);continue
        sha=hashlib.sha256(b).hexdigest()
        try:z=parse(b)
        except (ValueError,AssertionError,lzma.LZMAError) as e:
            R[side]=dict(bytes=len(b),sha256=sha,usable=False,parse=type(e).__name__);continue
        keys=list(z);h=Counter(k//3600 for k in keys)
        R[side]=dict(bytes=len(b),sha256=sha,usable=True,minutes=len(z),full_hours=sum(v==60 for v in h.values()),
            first_utc_minute=min(keys)//60 if keys else None,last_utc_minute=max(keys)//60 if keys else None,
            internal_gaps=sum(y-x>60 for x,y in zip(keys,keys[1:])))
        series[side]=z
    if len(series)==2:
        x,y=series['BID'],series['ASK']; common=x.keys()&y.keys()
        R['pair']=dict(minutes=len(common),close_bid_above_ask=sum(x[k][1]>y[k][1] for k in common),
            open_bid_above_ask=sum(x[k][0]>y[k][0] for k in common),
            zero_close_spreads=sum(x[k][1]==y[k][1] for k in common))
    out[d]=R
print(json.dumps(out,indent=2))

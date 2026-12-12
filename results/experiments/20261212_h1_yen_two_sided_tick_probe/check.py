from collections import Counter
import json,lzma,math,struct
from hashlib import sha256
from urllib.request import urlopen
from urllib.error import HTTPError,URLError

BASE="https://datafeed.dukascopy.com/datafeed/USDJPY/2021"
def sgn(d): return (d>0)-(d<0)
def parse(raw):
    stream=lzma.LZMADecompressor()
    data=stream.decompress(raw,max_length=4*1024*1024+1)
    if len(data)>4*1024*1024:return dict(state="inflate_limit")
    assert stream.eof and len(data)%20==0
    by={};last=-1;both=0;n=0
    for ms,ask,bid,av,bv in struct.iter_unpack(">IIIff",data):
        assert last<=ms<3600000 and 0<bid<=ask and math.isfinite(av+bv) and min(av,bv)>=0
        tick=(ms,bid,ask)
        minute=ms//60000
        if minute not in by:by[minute]=[tick,tick]
        else:by[minute][1]=tick
        both+=min(av,bv)>0;n+=1;last=ms
    assert n
    g=Counter()
    for a,b in by.values():
        if a[0]==b[0]:continue
        bd=sgn(b[1]-a[1]);mid=sgn(b[1]+b[2]-a[1]-a[2])
        g["qualified_minutes"]+=1
        g["disagree"]+=bd!=mid
        g["strict_flip"]+=bd*mid<0
    return dict(state="ok",ticks=n,minutes=len(by),both_sizes=both,sha256=sha256(raw).hexdigest(),
                **{k:g[k] for k in ("qualified_minutes","disagree","strict_flip")})
def fetch(p):
    try:
        with urlopen(f"{BASE}/{p}/06/15h_ticks.bi5",timeout=8) as r:raw=r.read(262145)
    except HTTPError as e:return dict(state=f"HTTP {e.code}")
    except (TimeoutError,URLError) as e:return dict(state=type(e).__name__)
    if len(raw)>262144:return dict(state="compressed_limit")
    if not raw:return dict(state="empty")
    return parse(raw)
if __name__=="__main__":
    sample=lzma.compress(struct.pack(">IIIff",1,101,100,1.,1.)+struct.pack(">IIIff",2,102,100,1.,1.))
    assert parse(sample)["disagree"]==1 and parse(sample)["strict_flip"]==0
    a=fetch("00")
    b=dict(state="not requested after access refusal") if a["state"] in ("HTTP 401","HTTP 403","HTTP 429") else fetch("06")
    print(json.dumps({"winter":a,"summer":b},sort_keys=True))

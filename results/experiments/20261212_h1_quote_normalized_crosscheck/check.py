import json,gzip,io
from pathlib import Path
from hashlib import sha256
from decimal import Decimal as D
from research.s3r_exotic.booktick_h1_285 import ns
S=10**9
PINS={
"2019-07-01-m0":"a2dbf2dc50350d0d582cb2b44942c36d1d499c288a142368e2dbcd09b44119d7",
"2020-07-01-m0":"596afa3fb90793321d996bd667b767270fc59c183f6d7f4d3a403fea47da24c2",
"2021-07-01-m0":"e8c4c770b803684093c44a62861c7950e96a6493620697f76cc3676d181115e9",
"2021-07-01-five":"b90b1e6224f3796aac848f2379348b80fb8a67ac679d67f0ba7b7a6a0f5972d4",
}
def apply(book,data):
    for side in ("bids","asks"):
        for p,q in data.get(side,[]):
            p,q=D(p),D(q);assert p>0 and q>=0
            if q==0:book[side].pop(p,None)
            else:book[side][p]=q
def extract(book):
    b=sorted(book["bids"],reverse=True)[:5];a=sorted(book["asks"])[:5]
    if len(b)<5 or len(a)<5 or b[0]>a[0]:return None
    depth=sum(book["bids"][k] for k in b),sum(book["asks"][k] for k in a)
    return (b[0],a[0]),depth,(depth[0]>depth[1])-(depth[0]<depth[1])
def micro(d):
    x=d.get("microtimestamp")
    return int(x)*1000 if isinstance(x,(int,str)) and str(x).isdigit() else None
def cat(x,w):
    return "absent" if x is None or w is None else "older" if x<w else "equal" if x==w else "newer"
def compute(events,t,mode):
    sel=[x for x in events if x[0]<t]
    js=[i for i,x in enumerate(sel) if x[1]=="snapshot"]
    if not js:return "no_snapshot",None
    assert len(js)==1
    j=js[0];snap=sel[j];w=micro(snap[2])
    if t-snap[0]>300*S:return "expired",None
    z={"asks":{},"bids":{}};apply(z,snap[2])
    if mode=="watermark":
        if w is None:return "no_timestamp",None
        ds=[x for x in sel if x[1]=="data" and cat(micro(x[2]),w)=="newer"]
    elif mode=="receive":
        ds=sel[j+1:]
    else:
        ds=sel[:j]+sel[j+1:]
    for _,k,d in ds:
        assert k=="data"
        apply(z,d)
    if len(z["bids"])<5 or len(z["asks"])<5:return "thin",None
    if max(z["bids"])>min(z["asks"]):return "crossed",None
    return "valid",extract(z)
def load_quotes():
    import csv
    from urllib.request import build_opener,Request,HTTPRedirectHandler
    url="https://datasets.tardis.dev/v1/bitstamp/quotes/2021/07/01/BTCUSD.csv.gz"
    p=Path("../tmp-h1-quote-normalized-fresh/btcusd-20210701.gz")
    class Deny(HTTPRedirectHandler):
        def redirect_request(self,*args,**kwargs):return None
    if not p.exists():
        with build_opener(Deny()).open(Request(url,headers={"Accept-Encoding":"identity"}),timeout=10) as r:
            assert r.status==200 and r.geturl()==url
            raw=r.read(24*1024**2+1);assert len(raw)<=24*1024**2
        p.write_bytes(raw)
    raw=p.read_bytes()
    assert len(raw)<=24*1024**2
    n=0
    with gzip.GzipFile(fileobj=io.BytesIO(raw)) as z:
        def lines():
            nonlocal n
            for line in z:
                n+=len(line);assert n<=64*1024**2
                yield line.decode("ascii")
        rd=csv.DictReader(lines())
        assert {"exchange","symbol","local_timestamp","ask_price","bid_price"}<=set(rd.fieldnames)
        out=[]
        a,b=ns("2021-07-01T00:00:00Z"),ns("2021-07-02T00:00:00Z")
        first5=a+300*S
        for row in rd:
            t=int(row["local_timestamp"])*1000
            assert a<=t<b and row["exchange"]=="bitstamp" and row["symbol"]=="BTCUSD"
            if t>=first5:break
            bid,ask=D(row["bid_price"]),D(row["ask_price"])
            if bid>0 and ask>=bid:out.append((t,(bid,ask)))
    assert all(x[0]<=y[0] for x,y in zip(out,out[1:]))
    return out,sha256(raw).hexdigest(),len(raw)
def run():
    from bisect import bisect_left
    from collections import Counter
    raw=Path("booktick_sources/bitstamp-2021-07-01-five.gz").read_bytes()
    assert sha256(raw).hexdigest()==PINS["2021-07-01-five"]
    events=[]
    for line in gzip.decompress(raw).splitlines():
        stamp,obj=line.decode().split(" ",1);v=json.loads(obj);k=v["event"]
        if k in ("data","snapshot"):
            events.append((ns(stamp),k,v["data"]))
    q,pin,size=load_quotes();times=[z[0] for z in q];sizes=Counter()
    flag=lambda a,b:(a>b)-(a<b)
    by={}
    t0=ns("2021-07-01T00:00:00Z")
    for mode in ("receive","watermark"):
        c=Counter();prev=None
        for s in range(5,301,5):
            t=t0+s*S;i=bisect_left(times,t)-1
            q0=q[i][1] if i>=0 and t-times[i]<30*S else None
            good,state=compute(events,t,mode)
            a=state[0] if good=="valid" else None
            c["quotes"]+=q0 is not None
            c["reconstructed"]+=a is not None
            if a is None or q0 is None:
                prev=None;continue
            c["paired"]+=1
            c["both_exact"]+=a==q0
            c["bid_exact"]+=a[0]==q0[0];c["ask_exact"]+=a[1]==q0[1]
            now=(sum(a),sum(q0))
            if prev:
                c["diff_pairs"]+=1
                c["same_direction"]+=flag(now[0],prev[0])==flag(now[1],prev[1])
            prev=now
        by[mode]=dict(c)
    return dict(quote_rows_5m=len(q),quote_sha=pin,quote_bytes=size,compare=by)
if __name__=="__main__":print(json.dumps(run()))

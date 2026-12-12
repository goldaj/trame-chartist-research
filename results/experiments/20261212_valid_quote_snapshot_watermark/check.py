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
def run():
    from collections import Counter
    assert cat(2000,2000)=="equal" and cat(1000,2000)=="older"
    out={}
    for name,pin in PINS.items():
        raw=Path(f"booktick_sources/bitstamp-{name}.gz").read_bytes()
        assert sha256(raw).hexdigest()==pin
        t0=ns(name[:10]+"T00:00:00Z")
        T=300 if name.endswith("five") else 60
        events=[]
        with gzip.GzipFile(fileobj=io.BytesIO(raw)) as z:
            for line in z:
                ts,obj=line.decode().split(" ",1);v=json.loads(obj);t=ns(ts)
                assert t0<=t<t0+T*S and v["channel"]=="diff_order_book_btcusd"
                k=v["event"]
                if k not in ("snapshot","data"):continue
                if k=="snapshot":assert v["generated"] is True
                events.append((t,k,v["data"]))
        assert all(a[0]<=b[0] for a,b in zip(events,events[1:]))
        j=[i for i,x in enumerate(events) if x[1]=="snapshot"]; assert len(j)==1
        j=j[0];sx=micro(events[j][2])
        sample=[Counter(cat(micro(x[2]),sx) for x in group) for group in (events[:j],events[j+1:])]
        modes=("receive","all","watermark"); c={k:Counter() for k in modes}; dx=Counter()
        for sec in range(5,T+1,5):
            t=t0+sec*S;r={}
            for k in modes:
                u,v=compute(events,t,k)
                assert (u,v)==compute([x for x in events if x[0]<t],t,k)
                c[k][u]+=1;r[k]=v
            if r["receive"] is not None and r["watermark"] is not None:
                dx["common"]+=1
                dx["bbo"]+=int(r["receive"][0]!=r["watermark"][0])
                dx["depth"]+=int(r["receive"][1]!=r["watermark"][1])
                dx["sign"]+=int(r["receive"][2]!=r["watermark"][2])
        out[name]=dict(snapshot_timestamp=sx is not None,snapshot_earlier_than_receipt=sx is not None and sx<=events[j][0],
                       delta_order_relative_to_snapshot=sample,status=c,receive_vs_watermark=dx)
    return out
if __name__=="__main__":print(json.dumps(run()))

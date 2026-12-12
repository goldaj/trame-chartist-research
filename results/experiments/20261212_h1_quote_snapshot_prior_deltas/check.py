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
def at(events,t,mode):
    sel=[x for x in events if x[0]<t]
    snap=[i for i,x in enumerate(sel) if x[1]=="snapshot"]
    z={"asks":{},"bids":{}}
    if mode=="empty":
        for _,k,d in sel:
            if k=="data":apply(z,d)
        return extract(z)
    if not snap:return None
    assert len(snap)==1
    j=snap[0]
    if t-sel[j][0]>300*S:return None
    apply(z,sel[j][2])
    if mode=="pre":
        for _,k,d in sel[:j]:
            if k=="data":apply(z,d)
    for _,k,d in sel[j+1:]:
        assert k=="data"
        apply(z,d)
    return extract(z)
def run():
    out={}; tape={}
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
        tape[name]=events
        j=[i for i,x in enumerate(events) if x[1]=="snapshot"]; assert len(j)==1
        j=j[0]
        counters=[0]*3
        used=bad=empty=0;different=[]
        for sec in range(5,T+1,5):
            t=t0+sec*S;y=at(events,t,"iso");z=at(events,t,"pre")
            assert y==at([x for x in events if x[0]<t],t,"iso")
            assert z==at([x for x in events if x[0]<t],t,"pre")
            empty+=at(events,t,"empty") is not None
            if y is None or z is None:bad+=1;continue
            used+=1
            for i in range(3):counters[i]+=int(y[i]!=z[i])
            if y!=z:different.append(sec)
        out[name]=dict(pre=j,checkpoints=used,bad=bad,empty_valid=empty,bbo=counters[0],depth=counters[1],sign=counters[2],last_different=max(different,default=None))
    a=tape["2021-07-01-m0"];b=tape["2021-07-01-five"];u=ns("2021-07-01T00:01:00Z")
    return dict(samples=out,minute_same_as_five_prefix=a==[x for x in b if x[0]<u])
if __name__=="__main__":print(json.dumps(run()))

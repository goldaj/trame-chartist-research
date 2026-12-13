import csv, io, json, math, sys, zipfile
from decimal import Decimal as D
from datetime import datetime,timezone
from hashlib import sha256
from pathlib import Path
TRADES="5f13993f85d76c1c37b12898b4d77adae43842296a0e283ffc6cd78aa53b6455"
KLINES="cb4cf36e1590663a803b28261189a719fd00bc1d8eef672378df02a934862df2"
START=int(datetime(2021,11,15,tzinfo=timezone.utc).timestamp()*1000)
MIN=60000
def data(path,pin):
    assert sha256(Path(path).read_bytes()).hexdigest()==pin
    with zipfile.ZipFile(path) as f:
        names=f.namelist()
        assert len(names)==1 and names[0].endswith(".csv")
        with f.open(names[0]) as z:
            yield from csv.reader(io.TextIOWrapper(z,encoding="utf-8",newline=""))
def bar(p,t):
    return math.floor(math.log(float(p/t))/.001)
H=60*MIN
G=[0,1000,5000,60000]
def one():
    return dict(vol=D(0),flow=D(0),price=None,band=None,profile={},first={},n=0)
def compute(rows,start,dt,hours):
    T=[]; i0=None; l=None;o=None;ix=-1
    for i,px,vol,quote,ms,*flags in rows:
        if i.lower() in ("id","trade_id"):continue
        i,ms=int(i),int(ms);p,v=D(px),D(vol)
        assert v>0 and p>0 and start<=ms<start+hours*dt and flags[0].lower() in ("true","false")
        if i0 is not None:assert i==i0+1 and ms>=l
        i0,l=i,ms
        h=(ms-start)//dt
        if h!=ix:
            assert h==ix+1
            ix=h; o=p
            T.append([o,[one() for _ in G]])
        b=bar(p,o);f=v if flags[0].lower()=="false" else -v
        until=start+dt*(ix+1)-ms
        for g,a in zip(G,T[-1][1]):
            if until<=g:break
            a["vol"]+=v;a["flow"]+=f;a["price"]=p;a["band"]=b;a["n"]+=1
            a["profile"][b]=a["profile"].get(b,D(0))+v
            if b not in a["first"]:a["first"][b]=[ms,v]
            elif a["first"][b][0]==ms:a["first"][b][1]+=v
    assert len(T)==hours
    for o,arr in T:
        for a,b in zip(arr,arr[1:]):assert a["n"]>=b["n"]>0
        for a in arr:assert sum(a["profile"].values())==a["vol"] and 0<a["profile"][a["band"]]<=a["vol"]
    return T
def sgn(v):return (v>0)-(v<0)
def summary(T):
    amount=sum(a[0]["vol"] for o,a in T)
    count=sum(a[0]["n"] for o,a in T)
    R=[]
    for j,g in enumerate(G):
        A=[(q,q[0],q[j]) for p,q in T]
        lost=sum(a["vol"]-b["vol"] for arr,a,b in A)
        kept=amount-lost
        R.append(dict(g=g,volume_removed=float(lost/amount),trades_removed=count-sum(b["n"] for arr,a,b in A),
          flow_sign=sum(sgn(a["flow"])!=sgn(b["flow"]) for arr,a,b in A),
          price_sign=sum(sgn(a["price"]-o)!=sgn(b["price"]-o) for o,(arr,a,b) in zip([p for p,arr in T],A)),
          end_band=sum(a["band"]!=b["band"] for arr,a,b in A),
          first_packets=sum(a["first"]!=b["first"] for arr,a,b in A),
          new_bands_missing=sum(len(a["first"].keys()-b["first"].keys()) for arr,a,b in A),
          off=float(sum(b["vol"]-b["profile"][b["band"]] for arr,a,b in A)/kept)))
    return dict(hours=len(T),trades=count,guards=R)
def check():
    fake=[["1","100","1","0","0","false"],["2","99","2","0","59000","true"],["3","99","2","0","59000","true"]]
    # Guard 1 s excludes both exactly at cutoff; larger guards keep the first transaction.
    z=compute(fake,0,120000,1)
    assert z[0][1][0]["flow"]==-3
    fake[1][4]=fake[2][4]="119000"
    z=compute(fake,0,120000,1)
    assert z[0][1][1]["flow"]==1 and z[0][1][1]["n"]==1 and z[0][1][0]["n"]==3
    assert summary(z)["guards"][1]["flow_sign"]==1
if __name__=="__main__":
    check()
    T=compute(data(sys.argv[1],TRADES),START,H,24)
    assert sum(a[0]["n"] for o,a in T)==1305209
    print(json.dumps(summary(T)))

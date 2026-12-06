"""Cross-venue diagnostic on twenty more predeclared BTC/USD weeks."""
import argparse
from datetime import datetime, timedelta, timezone
from hashlib import sha256
import json
from pathlib import Path
from time import sleep
from urllib.parse import urlencode
from urllib.request import Request, urlopen
import numpy as np
from research.s3r_exotic.dr8 import H1, confusion, ba
from research.s3r_exotic.reckon import record

PROTOCOL="d0e7e34bfd2153b3696fa5057ff22ad189f43981"
URL="https://api.exchange.coinbase.com/products/BTC-USD/candles"
DAY=24*H1
YEARS=tuple(f"{y}-{m:02}" for y in range(2017,2022) for m in (2,4,8,11))


def window(year):
    y,m=map(int,year.split("-"))
    start=datetime(y,m,8,tzinfo=timezone.utc)
    start+=timedelta(days=(-start.weekday())%7)
    return start,start+timedelta(days=7)


def stamp(t):
    return int(t.timestamp())


def query(year):
    iso=lambda t:t.strftime("%Y-%m-%dT%H:%M:%SZ")
    a,b=window(year)
    return URL+"?"+urlencode({"granularity":H1,"start":iso(a),"end":iso(b)})


def parse(raw,year):
    lo,hi=map(stamp,window(year))
    rows=json.loads(raw)
    assert isinstance(rows,list) and 0<len(rows)<=300
    out={}
    ignored=0
    for a in rows:
        assert isinstance(a,list) and len(a)==6
        t=a[0]
        assert isinstance(t,int) and t%H1==0
        if not lo<=t<hi:
            ignored+=1
            continue
        p=float(a[4])
        assert t+H1 not in out and np.isfinite(p) and p>0
        out[t+H1]=p
    return out,ignored


def acquire(folder):
    folder.mkdir(mode=0o700,parents=True,exist_ok=True)
    for year in YEARS:
        path=folder/f"coinbase_{year}.json"
        if path.exists():
            parse(path.read_bytes(),year)
            continue
        req=Request(query(year),headers={"Accept":"application/json","User-Agent":"TRAME-historical-research/1"})
        with urlopen(req,timeout=20) as r:
            assert r.status==200 and r.geturl()==query(year)
            raw=r.read(128_000)
        parse(raw,year)
        path.write_bytes(raw)
        sleep(1.)


def match(t,closes,lo,hi):
    eligible=(t>=lo+2*H1)&(t<hi)
    found=np.array([v in closes and v-H1 in closes for v in t])
    keep=eligible&found
    out=np.array([closes[v]>closes[v-H1] for v in t[keep]],dtype=bool)
    return eligible,keep,out


def check():
    lo,hi=map(stamp,window("2021-02"))
    assert window("2021-02")[0].strftime("%Y-%m-%d")=="2021-02-08"
    bucket=lambda t,v:[t,v,v,v,v,1.0]
    raw=json.dumps([bucket(lo,1.),bucket(lo+H1,2.),bucket(lo+2*H1,.1),bucket(hi,4.)]).encode()
    q,n=parse(raw,"2021-02")
    assert n==1 and list(q)==[lo+H1,lo+2*H1,lo+3*H1]
    t=np.array([lo+H1,lo+2*H1,lo+3*H1,lo+4*H1,hi])
    eligible,keep,y=match(t,q,lo,hi)
    np.testing.assert_array_equal(eligible,[False,True,True,True,False])
    np.testing.assert_array_equal(keep,[False,True,True,False,False])
    np.testing.assert_array_equal(y,[True,False])
    bad=json.dumps([bucket(lo,1.),bucket(lo,2.)]).encode()
    try:
        parse(bad,"2021-02")
    except AssertionError:
        pass
    else:
        raise AssertionError("ambiguous timestamp was accepted")


def audit(folder,root,out):
    check()
    a,ha=record(root,54)
    b,hb=record(root,115)
    for k in ("t","y","prior","cut"):
        np.testing.assert_array_equal(a[k],b[k])
    t,y,pri=a["t"],a["y"],a["prior"]
    assert len(t)==43800 and np.all(t[:-1]<t[1:]) and t.max()<int(np.datetime64("2022","s").astype(int))
    data={}
    cl=[]
    bs=[]
    for year in sorted(YEARS):
        path=folder/f"coinbase_{year}.json"
        raw=path.read_bytes()
        closes,ignored=parse(raw,year)
        lo,hi=map(stamp,window(year))
        eligible,keep,target=match(t,closes,lo,hi)
        ct=t[keep]
        q1,q2,p0=a["cut"][keep],b["min5"][keep],pri[keep]
        native=y[keep]
        label_list=(native,target)
        pieces=np.stack([[confusion(s,x,p0) for x in (q1,q2)] for s in label_list])
        day=(ct//DAY)
        cl.append(pieces.sum(2))
        bs.append(np.stack([pieces[:,:,day==d].sum(2) for d in range(lo//DAY,hi//DAY)]))
        data[str(year)]=dict(start_utc=window(year)[0].isoformat(),end_utc=window(year)[1].isoformat(),
            sha256=sha256(raw).hexdigest(),candles=len(closes),out_of_window=ignored,
            eligible_bitstamp=int(eligible.sum()),eligible_clock=int((hi-lo)//H1-2),matched=len(ct),
            label_agreement=int((native==target).sum()),
            yearly_ba=ba(pieces.sum(2)).tolist(),
            brier_numerator=[[float(np.sum((p-q)**2)) for p in (q1,q2)] for q in label_list])
    n=sum(v["matched"] for v in data.values())
    agree=sum(v["label_agreement"] for v in data.values())
    assert n>0
    r=np.random.default_rng(20261206)
    draws=np.stack([r.integers(len(x),size=(2000,len(x))) for x in bs])
    z=ba(sum(m[d].sum(1) for m,d in zip(bs,draws)))
    diff=z[:,:,0]-z[:,:,1]
    delta=diff[:,1]-diff[:,0]
    point=ba(np.stack(cl).sum(0))
    pn=point[:,0]-point[:,1]
    brier=np.sum([v["brier_numerator"] for v in data.values()],axis=0)/n
    for d in data.values():
        d["brier"]=(np.array(d.pop("brier_numerator"))/d["matched"]).tolist() if d["matched"] else None
    payload=dict(protocol=PROTOCOL,upstream_content_sha256=[ha,hb],numpy=np.__version__,matched=n,
        n_potential=sum(v["eligible_clock"] for v in data.values()),label_agreement_count=agree,label_agreement=agree/n,
        rows=["bitstamp","coinbase"],columns=["cut","censored"],ba=point.tolist(),brier=brier.tolist(),
        paired_gap=pn.tolist(),gap_ci95=np.nanquantile(diff,[.025,.975],axis=0).T.tolist(),
        delta=float(pn[1]-pn[0]),delta_ci95=np.nanquantile(delta,[.025,.975]).tolist(),weeks=data,
        implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest())
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(payload,indent=2,sort_keys=True,allow_nan=False)+"\n")
    print(json.dumps({k:payload[k] for k in ("matched","n_potential","label_agreement","ba","paired_gap","delta","delta_ci95")}))


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--private",type=Path,required=True)
    p.add_argument("--root",type=Path,default=Path("."))
    p.add_argument("--out",type=Path,required=True)
    p.add_argument("--fetch",action="store_true")
    a=p.parse_args()
    check()
    if a.fetch:
        acquire(a.private)
    audit(a.private,a.root,a.out)

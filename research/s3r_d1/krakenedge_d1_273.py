"""One fixed Kraken block using bounded cursor continuation."""
import argparse,csv,json,math,time
from decimal import Decimal
from hashlib import sha256
from pathlib import Path
from zipfile import ZipFile
from research.s3r_d1 import krakenpage_d1_271 as k
from research.s3r_d1 import sixtape_d1_252 as s
PROTOCOL="60186f21e01af4bbaa4112208ecd29e3ee16b619"
START=k.START
END=START+6*3600
PAGE1_PIN="28df94e3e49a7af7f4ede880b3e0aa7cbf1c78a81cbc3fd91db528329c4dff3f"
BITFINEX_PIN="17f2af3e701ed46dc6f75e7b6e9a4800964b768fd36db20e973d93966e684655"
BINANCE_PIN="e357bcabe83133b936313a3c3c7ba2edf7fb6f83625e23017fd52fea470419f7"

def rows(data,cursor,seen,old,previous):
    assert not data["error"]
    d=data["result"]
    next_cursor=int(d["last"])
    assert next_cursor>cursor
    a=d["XXBTZUSD"]
    assert 0<len(a)<=1000
    original_last=a[-1]
    dropped=int(previous is not None and a[0]==previous)
    a=a[dropped:]
    assert a
    q=[]
    for p,v,t,side,kind,misc,i in a:
        assert START<=t and t>=old and i not in seen and side in ("b","s")
        assert 0<float(p)<math.inf and 0<float(v)<math.inf
        q.append((int(t*1000),Decimal(p)*Decimal(v)*(-1 if side=="s" else 1)))
        seen.add(i); old=t
    return next_cursor,q,old,original_last,dropped

def paired(q):
    s.START=START*1000
    s.END=END*1000
    x=Path("twoside_sources/bitfinex-2019-01-17T18-00-24-00Z.json").read_bytes()
    assert sha256(x).hexdigest()==BITFINEX_PIN
    f=[(z[1],Decimal(str(z[2]))*Decimal(str(z[3]))) for z in json.loads(x)]
    p=Path("printclock_sources/BTCUSDT-aggTrades-2019-01-17.zip")
    assert sha256(p.read_bytes()).hexdigest()==BINANCE_PIN
    b=[]
    with ZipFile(p) as z, z.open(p.stem+".csv") as stream:
        for _,price,qty,_,_,stamp,side,_ in csv.reader(line.decode("ascii") for line in stream):
            t=int(stamp)
            if t>=s.END: break
            if t>=s.START:
                b.append((t,Decimal(price)*Decimal(qty)*(-1 if side.lower()=="true" else 1)))
    out={}
    for m in (0,1000):
        v=s.sign(q,m)
        out[str(m)]={"bitfinex":s.pilot.compare(v,s.sign(f,m)),"binance":s.pilot.compare(v,s.sign(b,m))}
    return out

def test():
    a=["1","2",START,"b","m","",17]
    b=["1","2",START+1,"s","m","",18]
    o={"error":[],"result":{"XXBTZUSD":[a,b],"last":str(START*10**9+1000)}}
    assert rows(o,START*10**9,{17},START,a)[-1]==1
    try:
        rows(o,START*10**9,{17},START,[*a[:1],"3",*a[2:]])
    except AssertionError: pass
    else: raise AssertionError("different boundary duplicate accepted")

def run(out,network):
    test()
    root=Path("kraken_sources")
    a=(root/"xbtusd-2019-01-17-page1.json").read_bytes()
    assert sha256(a).hexdigest()==PAGE1_PIN
    assert sha256((root/"xbtusd-2019-01-17-page2.json").read_bytes()).hexdigest()=="10b6d4e24055ff6b9ea19d4f7b6f91a9a448787cf4da8d8e2d6dc30d13b1fc92"
    seen=set()
    previous=None
    cursor=START*10**9
    q=[]
    old=float(START)
    pages=[]
    qualified=False
    status="page_budget_exhausted"
    for j in range(1,6):
        if j>1:
            p=root/f"xbtusd-2019-01-17-page{j}.json"
            if network and not (p.exists() or p.with_suffix(".status.json").exists()):
                time.sleep(1.1)
            k.URL=f"https://api.kraken.com/0/public/Trades?pair=XBTUSD&since={cursor}"
            a=k.fetch(p,network)
            if not isinstance(a,bytes):
                status=a["status"]
                break
        pin=sha256(a).hexdigest()
        try:
            cursor,r,old,previous,dropped=rows(json.loads(a),cursor,seen,old,previous)
        except (ValueError,TypeError,KeyError,AssertionError):
            pages.append(dict(page=j,bytes=len(a),sha256=pin,status="unqualified"))
            status="unqualified_page"
            break
        pages.append(dict(page=j,bytes=len(a),sha256=pin,rows=len(r),boundary_duplicates=dropped))
        q.extend((t,v) for t,v in r if t<END*1000)
        if old>=END:
            qualified=True
            status="reached_end"
            break
    n=[sum(START*1000+i*3600000<=t<START*1000+(i+1)*3600000 for t,v in q) for i in range(6)]
    qualified=qualified and all(n)
    rec=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
             pages=pages,n_per_hour=n,covered=qualified,status=status,first_party_exchange_clock_only=True,trained=False)
    if qualified: rec["concordance"]=paired(q)
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(rec,sort_keys=True,indent=2)+"\n")
    print(json.dumps(rec,sort_keys=True))
if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--out",type=Path,required=True)
    p.add_argument("--fetch",action="store_true")
    a=p.parse_args()
    run(a.out,a.fetch)

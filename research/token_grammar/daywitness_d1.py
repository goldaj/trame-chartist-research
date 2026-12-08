"""Cross-resolution identifiability on Bitstamp UTC daily and hourly candles."""
from collections import Counter
import gzip,csv
from datetime import datetime,timezone
from decimal import Decimal
from hashlib import sha256
import json
from pathlib import Path
from research.token_grammar.orderwitness_h1 import direction,scan,check as check_order
from research.token_grammar.triscope import files

PROTOCOL="ab3fc711d12aba04599423653daf262917f4a75f"
HOUR=3600
DAY=24*HOUR
def time(y):
    return int(datetime(y,1,1,tzinfo=timezone.utc).timestamp())

def read(kind,width):
    result={};pins={}
    for p in files(Path("input"),kind):
        pins[p.name]=sha256(p.read_bytes()).hexdigest()
        with (gzip.open(p,"rt",encoding="utf-8") if p.suffix==".gz" else p.open("r",encoding="utf-8")) as f:
            rr=csv.reader(f)
            assert next(rr)[:6]==["datetime_utc","open","high","low","close","volume"]
            for row in rr:
                if row[0][:4]>="2022":break
                assert row[0].endswith("+00:00")
                t=int(datetime.fromisoformat(row[0]).timestamp())
                if t<time(2017)-DAY:continue
                o,h,l,c,v=map(Decimal,row[1:6])
                assert t%width==0 and t not in result and l>0 and l<=min(o,c)<=max(o,c)<=h and v>=0
                result[t]=(o,h,l,c,v)
    return result,pins

def pack(cur,h,t):
    keys=range(t,t+DAY,HOUR)
    if any(k not in h for k in keys):return "hour_incomplete",None
    seq=[h[k] for k in keys]
    items=[x for x in seq if x[4]>0]
    if not items:return "hour_empty",None
    recon=(items[0][0],max(k[1] for k in items),min(k[2] for k in items),items[-1][3])
    return ("complete",seq) if recon==cur[:4] else ("ohlc_disagree",None)

def check():
    check_order()
    row=(100,104,96,101,4);h={k:row for k in range(0,DAY,HOUR)}
    assert pack(row,h,0)[0]=="complete"
    h.pop(2*HOUR);assert pack(row,h,0)[0]=="hour_incomplete"

def run(out):
    check();d,dpins=read("D1",DAY);h,hpins=read("H1",HOUR);data={}
    for year in range(2017,2022):
        g=Counter();orders=Counter();toclose=Counter()
        for ts in range(time(year),time(year+1),DAY):
            cur,prev=d.get(ts),d.get(ts-DAY)
            if cur is None or cur[4]<=0:g["invalid_current"]+=1;continue
            if prev is None or prev[1]<=prev[2] or prev[4]<=0:g["invalid_prev"]+=1;continue
            tag,seq=pack(cur,h,ts);g[tag]+=1
            if tag!="complete":continue
            radius=(prev[1]-prev[2])/2;a=prev[3]-radius;b=prev[3]+radius
            p=direction(cur,a,b);g["parent_"+p]+=1
            if p!="ambiguous":continue
            fine,i=scan(seq,a,b);c,j=scan(seq,a,b,True)
            assert fine!="none" and i>=0
            orders[fine]+=1;toclose["hour_"+fine+"_close_"+c]+=1
        data[str(year)]=dict(counts=dict(g),orders=dict(orders),close_counts=dict(toclose))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),daily_sha256=dpins,hourly_sha256=hpins,years=data),sort_keys=True,indent=2)+"\n")
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))

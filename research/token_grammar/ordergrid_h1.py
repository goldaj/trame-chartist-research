"""Bitstamp hourly barrier witness; stream minutes and keep tokens private."""
from collections import Counter
import csv,gzip
from datetime import datetime,timezone
from decimal import Decimal
from hashlib import sha256
import json
from itertools import groupby
from pathlib import Path
from research.token_grammar.orderwitness_h1 import direction,scan,check as check_order
from research.token_grammar.triscope import files

PROTOCOL="5245b525084810b0688ffdbc58da4d7c4bf57529"
HOUR=3600
EPOCH=datetime(1970,1,1,tzinfo=timezone.utc)
def time(y):return int((datetime(y,1,1,tzinfo=timezone.utc)-EPOCH).total_seconds())

def stream(path,width):
    last=-1
    with gzip.open(path,"rt",encoding="utf-8") as f:
        rr=csv.reader(f)
        assert next(rr)[:6]==["datetime_utc","open","high","low","close","volume"]
        for row in rr:
            if row[0][:4]>="2022":break
            assert row[0].endswith("+00:00")
            t=int((datetime.fromisoformat(row[0])-EPOCH).total_seconds())
            assert t%width==0 and t>last;last=t
            if t<time(2017)-HOUR:continue
            yield t,tuple(map(Decimal,row[1:6]))

def classify(hour,bars,cur,old):
    if cur is None or cur[4]<=0:return "invalid_hour",None
    if old is None or old[4]<=0 or old[1]<=old[2]:return "invalid_prev",None
    if [t for t,_ in bars]!=list(range(hour,hour+HOUR,60)):return "incomplete",None
    seq=[r for _,r in bars];active=[r for r in seq if r[4]>0]
    if not active:return "no_trades",None
    recon=(active[0][0],max(k[1] for k in active),min(k[2] for k in active),active[-1][3])
    if recon!=cur[:4]:return "ohlc_disagree",None
    radius=(old[1]-old[2])/2;a=old[3]-radius;b=old[3]+radius
    p=direction(cur,a,b);f,i=scan(seq,a,b);c,j=scan(seq,a,b,True)
    if p!="ambiguous":assert f==p
    return "eligible",(p,f,i,c,j)

def check():
    check_order()
    row=(100,104,96,101,4);seq=[(t,row) for t in range(0,HOUR,60)]
    assert classify(0,seq[:-1],row,row)[0]=="incomplete"
    q,r=classify(0,seq,row,(100,104,96,100,4));assert q=="eligible" and r[:2]==("ambiguous","ambiguous")

def run(out):
    check();paths=files(Path("input"),"H1");pins={p.name:sha256(p.read_bytes()).hexdigest() for p in paths}
    hx={k:v for p in paths for k,v in stream(p,HOUR)}
    out.mkdir(parents=True,exist_ok=True);data={}
    with (out/"private_tokens.csv").open("w") as f:
        writer=csv.writer(f);writer.writerow(("hour_end","coarse","minute_ohlc","first_minute","minute_close","first_close_minute"))
        for year in range(2017,2022):
            lo,hi=time(year),time(year+1)
            p=Path("input")/f"BTCUSD_bitstamp_1min_{year}.csv.gz";pins[p.name]=sha256(p.read_bytes()).hexdigest()
            g=Counter();orders=Counter();toclose=Counter();expected=lo
            for h,bars in groupby(stream(p,60),key=lambda x:x[0]//HOUR*HOUR):
                if not lo<=h<hi:continue
                g["absent_hour_minutes"]+=(h-expected)//HOUR;expected=h+HOUR
                k,row=classify(h,list(bars),hx.get(h),hx.get(h-HOUR));g[k]+=1
                if row is None:continue
                c,f,i,k,j=row;g["parent_"+c]+=1;writer.writerow((h+HOUR,*row))
                if c=="ambiguous":
                    orders[f]+=1;toclose["minute_"+f+"_close_"+k]+=1
            g["absent_hour_minutes"]+=(hi-expected)//HOUR
            assert sum(v for k,v in g.items() if not k.startswith("parent_"))==(hi-lo)//HOUR
            data[str(year)]=dict(counts=dict(g),orders=dict(orders),close_counts=dict(toclose))
    priv=sha256((out/"private_tokens.csv").read_bytes()).hexdigest()
    (out/"metrics.json").write_text(json.dumps(dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),archive_pins=pins,private_tokens_sha256=priv,years=data),sort_keys=True,indent=2)+"\n")
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))

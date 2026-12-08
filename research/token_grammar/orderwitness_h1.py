"""Audit what trade-bearing minute bars reveal about barrier ordering."""
from collections import Counter
import csv
from datetime import datetime,timezone
from decimal import Decimal
from hashlib import sha256
from io import TextIOWrapper
import json
from pathlib import Path
import zipfile
from research.token_grammar.asyncminutes_h1 import MINUTE,HOUR
PROTOCOL="ce79b0c60eb26895218e280733b1219e1adfd71a"

def read(root,width,month,start,stop):
    path=root/f"BTCUSDT-{width}-{month}.zip"; step=MINUTE if width=="1m" else HOUR
    h=sha256(path.read_bytes()).hexdigest()
    pin,name=path.with_suffix(".zip.CHECKSUM").read_text().split()
    assert h==pin and name.lstrip("*")==path.name
    rows={}
    with zipfile.ZipFile(path) as z, z.open(path.with_suffix(".csv").name) as stream:
        for cells in csv.reader(TextIOWrapper(stream,encoding="ascii")):
            t,e,n=map(int,(cells[0],cells[6],cells[8]))
            assert t%step==0 and e==t+step-1 and n>=0
            if not start<=t<stop:continue
            o,hi,lo,c=map(Decimal,cells[1:5]);assert lo>0 and lo<=min(o,c)<=max(o,c)<=hi and t not in rows
            rows[t]=(o,hi,lo,c,n)
    return rows,h

def direction(row,lower,upper,close=False):
    o,h,l,c,n=row
    if n==0:return "none"
    if close:
        return "up" if c>=upper else "down" if c<=lower else "none"
    if o>=upper:return "up"
    if o<=lower:return "down"
    up=h>=upper;dn=l<=lower
    if up and dn:return "ambiguous"
    return "up" if up else "down" if dn else "none"

def scan(rows,a,b,close=False):
    for i,r in enumerate(rows):
        f=direction(r,a,b,close)
        if f!="none":return f,i
    return "none",-1

def check():
    p=(100,104,96,101,4);u=[(100,104,100,104,2),(96,101,96,101,2)]
    d=[(100,100,96,96,2),(104,104,101,101,2)]
    assert direction(p,98,102)=="ambiguous" and scan(u,98,102)==("up",0) and scan(d,98,102)==("down",0)
    assert scan([p,u[0]],98,102)==("ambiguous",0)
    assert direction((102,104,94,101,3),98,102)=="up"
    assert direction((102,104,94,101,0),98,102)=="none"

def run(out):
    check(); all_months={}
    for year in range(2017,2022):
        nov=f"{year}-11";octo=f"{year}-10";lo=int(datetime(year,11,1,tzinfo=timezone.utc).timestamp())*1000
        hi=lo+30*24*HOUR
        m,ms=read(Path("binance_minute_5"),"1m",nov,lo,hi)
        h,hs=read(Path("crossvenue02"),"1h",nov,lo,hi)
        prev,ps=read(Path("crossvenue02"),"1h",octo,lo-HOUR,lo);h.update(prev)
        g=Counter();orders=Counter();toclose=Counter()
        for t in range(lo,hi,HOUR):
            curr,old=h.get(t),h.get(t-HOUR)
            keys=range(t,t+HOUR,MINUTE)
            if curr is None or any(i not in m for i in keys):g["incomplete"]+=1;continue
            seq=[m[i] for i in keys]
            if curr[-1]!=sum(row[-1] for row in seq):g["count_disagree"]+=1;continue
            g["count_complete"]+=1
            if old is None or old[-1]==0 or old[1]==old[2]:g["invalid_prev"]+=1;continue
            active=[row for row in seq if row[-1]>0]
            if not active:g["no_trades"]+=1;continue
            recon=(active[0][0],max(x[1] for x in active),min(x[2] for x in active),active[-1][3])
            if recon!=curr[:4]:g["ohlc_disagree"]+=1;continue
            threshold=(old[1]-old[2])/2;a=old[3]-threshold;b=old[3]+threshold
            p=direction(curr,a,b);g["eligible"]+=1;g["parent_"+p]+=1
            if p!="ambiguous":continue
            child,i=scan(seq,a,b)
            assert child!="none" and i>=0
            c,j=scan(seq,a,b,True)
            orders[child]+=1
            toclose[("minute_"+child+"_close_"+c)]+=1
        all_months[nov]=dict(hour_sha256=hs,minute_sha256=ms,prev_archive_sha256=ps,counts=dict(g),orders=dict(orders),close_counts=dict(toclose))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),months=all_months),sort_keys=True,indent=2)+"\n")
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))

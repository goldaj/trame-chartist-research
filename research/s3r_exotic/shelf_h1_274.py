"""Small Tardis Bitstamp top-of-book qualification, no model."""
import argparse
from bisect import bisect_right
import csv
from datetime import datetime, timezone
from gzip import GzipFile
from hashlib import sha256
from io import BytesIO, StringIO
import json
from math import isfinite
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.request import HTTPRedirectHandler, Request, build_opener

PROTOCOL="f1a120e8b064f0f52d9875225d7e603bd9a21710"
URL="https://datasets.tardis.dev/v1/bitstamp/quotes/2019/07/01/BTCUSD.csv.gz"
NAMES="exchange symbol timestamp local_timestamp ask_amount ask_price bid_price bid_amount".split()
START=int(datetime(2019,7,1,tzinfo=timezone.utc).timestamp())*10**6
SEC=10**6
HOUR=3600*SEC
LIMIT=8*2**20
RAW=40*2**20


class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, *args, **kwargs):
        return None


def acquire(p,fetch):
    if p.exists():
        return p.read_bytes()
    if not fetch:
        raise FileNotFoundError(p)
    req=Request(URL,headers={"User-Agent":"TRAME-historical-research/1"})
    with build_opener(NoRedirect()).open(req,timeout=18) as fd:
        assert fd.status==200 and fd.geturl()==URL
        b=fd.read(LIMIT+1)
    if len(b)>LIMIT:
        raise ValueError("compressed_byte_ceiling")
    p.parent.mkdir(parents=True,exist_ok=True)
    p.write_bytes(b)
    return b


def parse(blob):
    if len(blob)>LIMIT:
        raise ValueError("compressed_byte_ceiling")
    with GzipFile(fileobj=BytesIO(blob)) as stream:
        raw=stream.read(RAW+1)
    if len(raw)>RAW:
        raise ValueError("decoded_byte_ceiling")
    rows=csv.DictReader(StringIO(raw.decode("ascii")))
    assert len(rows.fieldnames)==8 and set(rows.fieldnames)==set(NAMES)
    data=[]
    for row in rows:
        assert row["exchange"]=="bitstamp" and row["symbol"]=="BTCUSD"
        ts,recv=(int(row[k]) for k in ("timestamp","local_timestamp"))
        assert START<=recv<START+24*HOUR
        bid,ask,bs,ass=(float(row[k]) for k in ("bid_price","ask_price","bid_amount","ask_amount"))
        data.append((ts,recv,bid,ask,bs,ass))
    return data,len(raw)


def count_events(data):
    found=[0,0]
    depth=[None,None]
    prev=None
    for row in data:
        if row is None:
            prev=None
            depth=[None,None]
            continue
        if prev is None or prev[2:4]!=row[2:4] or row[1]-prev[1]>5*SEC:
            depth=[None,None]
        else:
            for k in (0,1):
                q=row[4+k]
                old=prev[4+k]
                if depth[k] is not None:
                    at,needed=depth[k]
                    if row[1]-at>5*SEC:
                        depth[k]=None
                    elif q>=needed:
                        found[k]+=1
                        depth[k]=None
                        continue
                if depth[k] is None and q<=.5*old:
                    depth[k]=(row[1],.8*old)
        prev=row
    return found


def stamp(data,cut):
    recv=[r[1] for r in data]
    i=bisect_right(recv,cut)-1
    j=max((k for k,r in enumerate(data) if r[0]<=cut),
          key=lambda k:(data[k][0],k),default=-1)
    return (i if i<0 or cut-recv[i]<=60*SEC else -1),j


def check():
    a=(20*SEC,20*SEC,100,101,10,10)
    b=(21*SEC,21*SEC,100,101,5,10)
    c=(23*SEC,23*SEC,100,101,8,10)
    f=(22*SEC,24*SEC,100,101,99,10)
    assert count_events([a,b,c])==[1,0]
    assert count_events([a,b,None,c])==[0,0]
    assert stamp([a,b,c],23*SEC)==(2,2)
    assert stamp([a,b,c,f],22*SEC)==(1,3)
    assert stamp([a,b,c,f],19*SEC)[0]==-1
    assert stamp([a,b,c,f],22*SEC)[0]==stamp([a,b,c],22*SEC)[0]


def run(path,out,fetch):
    check()
    try:
        blob=acquire(path,fetch)
        rows,nraw=parse(blob)
        assert rows and all(a[1]<=b[1] for a,b in zip(rows,rows[1:]))
        good=[r if all(isfinite(x) and x>0 for x in r[2:]) and r[2]<r[3] else None for r in rows]
        usable=[x for x in good if x is not None]
        lags=sorted(r[1]-r[0] for r in usable)
        cuts=[stamp(usable,START+i*HOUR) for i in range(1,24)]
        events=count_events(good)
        assertions=dict(rows=len(rows),invalid_quotes=len(rows)-len(usable),receive_clock_nondecreasing=True,
            receive_clock_ties=sum(a[1]==b[1] for a,b in zip(rows,rows[1:])),
            exchange_clock_reversals=sum(a[0]>b[0] for a,b in zip(usable,usable[1:])),
            exchange_ahead_of_receive=sum(x<0 for x in lags),
            signed_receive_minus_exchange_us_median=lags[len(lags)//2],
            signed_receive_minus_exchange_us_p99=lags[int(.99*(len(lags)-1))],
            receive_gaps_over_5s=sum(b[1]-a[1]>5*SEC for a,b in zip(usable,usable[1:])),
            intraday_hour_cutoffs=23,causally_covered=sum(i>=0 for i,j in cuts),
            covered_but_different_by_exchange_clock=sum(i>=0 and i!=j for i,j in cuts),
            covered_exchange_choice_not_yet_received=sum(i>=0 and j>=0 and usable[j][1]>START+k*HOUR
                for k,(i,j) in enumerate(cuts,1)),bid_shrink_then_return=events[0],ask_shrink_then_return=events[1],
            gzip_bytes=len(blob),decoded_bytes=nraw,gzip_sha256=sha256(blob).hexdigest(),status="qualified")
    except HTTPError as e:
        assertions=dict(status=f"http_{e.code}")
    except (TimeoutError,URLError):
        assertions=dict(status="network_error")
    except ValueError as e:
        assertions=dict(status=str(e))
    result=dict(protocol=PROTOCOL,source=URL,trained=False,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),**assertions)
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    print(json.dumps(result,sort_keys=True))


if __name__=="__main__":
    arg=argparse.ArgumentParser()
    arg.add_argument("--out",type=Path,required=True)
    arg.add_argument("--fetch",action="store_true")
    arg.add_argument("--cache",type=Path,default=Path("shelf_sources/bitstamp-quotes-2019-07-01.csv.gz"))
    a=arg.parse_args()
    run(a.cache,a.out,a.fetch)

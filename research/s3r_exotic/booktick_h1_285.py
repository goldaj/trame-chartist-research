"""One documented public Bitstamp replay minute; publish only source metadata."""
import argparse
from collections import Counter
from datetime import datetime, timezone
from gzip import GzipFile
from hashlib import sha256
from io import BytesIO
import json
from pathlib import Path
import re
from urllib.error import HTTPError,URLError
from urllib.parse import urlencode
from urllib.request import build_opener,Request
from research.s3r_exotic.shelf_h1_274 import NoRedirect

PROTOCOL="1c52dcfa38c42290f003e6ff7223456049e6e282"
MINUTE="2019-07-01T00:00:"
URL="https://api.tardis.dev/v1/data-feeds/bitstamp?"+urlencode(dict(
    **{"from":"2019-07-01"},offset=0,sliceSize=1,filters=json.dumps(
    [{"channel":"diff_order_book","symbols":["btcusd"]}],separators=(",",":"))))
LIMIT=2*2**20
RAW=8*2**20


def ns(t):
    m=re.fullmatch(r"(\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d)(?:\.(\d{1,9}))?Z",t)
    if m is None: raise ValueError("unexpected_capture_time")
    s=int(datetime.fromisoformat(m[1]).replace(tzinfo=timezone.utc).timestamp())
    return s*10**9+int((m[2] or "").ljust(9,"0"))


def eligible(recv,ex,cut):
    return [i for i,(r,e) in enumerate(zip(recv,ex)) if r<=cut],[
        i for i,(r,e) in enumerate(zip(recv,ex)) if e is not None and e<=cut<r]


def check():
    t=ns(MINUTE+"01Z")
    assert ns(MINUTE+"01.000000001Z")==t+1
    assert eligible([t+1,t+3],[t,t+1],t+2)==([0],[1])


def get(p,fetch):
    if p.exists():
        return p.read_bytes()
    if not fetch:
        raise FileNotFoundError(p)
    req=Request(URL,headers={"User-Agent":"TRAME-historical-research/1","Accept-Encoding":"gzip"})
    with build_opener(NoRedirect()).open(req,timeout=12) as res:
        assert res.status==200 and res.geturl()==URL
        payload=res.read(LIMIT+1)
        if res.headers.get("Content-Encoding","").lower()!="gzip":
            raise ValueError("unexpected_encoding")
    if len(payload)>LIMIT:
        raise ValueError("compressed_byte_ceiling")
    p.parent.mkdir(parents=True,exist_ok=True)
    p.write_bytes(payload)
    return payload


def analyze(blob):
    if len(blob)>LIMIT:
        raise ValueError("compressed_byte_ceiling")
    with GzipFile(fileobj=BytesIO(blob)) as stream:
        raw=stream.read(RAW+1)
    if len(raw)>RAW: raise ValueError("decoded_byte_ceiling")
    recv=[]; ex=[]; fields=Counter(); lo=ns(MINUTE+"00Z");hi=lo+60*10**9
    for line in raw.decode("utf8").splitlines():
        if line.strip().lower()=="disconnect":
            fields["bare_disconnect"]+=1
            continue
        if not line.strip(): continue
        s,_,body=line.partition(" ")
        t=ns(s); event=json.loads(body)
        if not isinstance(event,dict): raise ValueError("unexpected_message_object")
        if not lo<=t<hi: fields["outside_minute"]+=1
        evt=event.get("event")
        fields["json_messages"]+=1
        if evt in ("disconnect","bts:request_reconnect"): fields["disconnect_events"]+=1
        if event.get("generated") is True: fields["generated_explicitly"]+=1
        d=event.get("data")
        if not isinstance(d,dict): d={}
        if event.get("channel")=="diff_order_book_btcusd": fields["native_book_channel"]+=1
        if (isinstance(d.get("bids"),list) and isinstance(d.get("asks"),list)):
            fields["both_side_arrays"]+=1
            if d.get("generated") is True: fields["nested_generated_explicitly"]+=1
        ts=d.get("microtimestamp")
        exchange=int(ts)*1000 if isinstance(ts,(str,int)) and str(ts).isdigit() else None
        recv.append(t);ex.append(exchange)
    lag=sorted(r-e for r,e in zip(recv,ex) if e is not None)
    a,b=eligible(recv,ex,lo+30*10**9)
    return dict(status="received" if recv else "empty",fields=dict(fields),compressed_bytes=len(blob),
            decoded_bytes=len(raw),cache_sha256=sha256(blob).hexdigest(),
            capture_inversions=sum(x>y for x,y in zip(recv,recv[1:])),capture_ties=sum(x==y for x,y in zip(recv,recv[1:])),
            native_microtimestamp_count=len(lag),negative_lag_count=sum(x<0 for x in lag),
            median_receive_minus_exchange_microseconds=lag[len(lag)//2]/1000 if lag else None,
            at_second_30_received=len(a),at_second_30_ghost_exchange_only=len(b))


def run(p,out,fetch):
    check()
    try:
        stats=analyze(get(p,fetch))
    except HTTPError as e:
        stats=dict(status=f"http_{e.code}")
    except (TimeoutError,URLError):
        stats=dict(status="network_error")
    except (ValueError,OSError) as e:
        # Never publish payload, account details, paths or query from a response.
        stats=dict(status="format_or_size_unqualified",kind=type(e).__name__)
    stats.update(protocol=PROTOCOL,source_docs="https://docs.tardis.dev/api/http-api-reference",
        endpoint=URL,trained=False,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest())
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(stats,sort_keys=True,indent=2)+"\n")
    print(json.dumps(stats,sort_keys=True))


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--out",type=Path,required=True)
    p.add_argument("--fetch",action="store_true")
    p.add_argument("--cache",type=Path,default=Path("booktick_sources/bitstamp-2019-07-01-m0.gz"))
    a=p.parse_args()
    run(a.cache,a.out,a.fetch)

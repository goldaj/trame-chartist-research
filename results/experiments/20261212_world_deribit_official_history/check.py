from datetime import datetime,timezone
import json,re,urllib.request,urllib.parse,urllib.error
from concurrent.futures import ThreadPoolExecutor
P="https://www.deribit.com/api/v2/public/get_last_trades_by_currency_and_time"
DATES=("2019-08-01","2020-07-15","2021-10-15")
def probe(d):
    t=int(datetime.fromisoformat(d+"T12:00:00").replace(tzinfo=timezone.utc).timestamp()*1000)
    args=dict(currency="BTC",kind="option",count=25,sorting="asc",start_timestamp=t,end_timestamp=t+599999)
    try:
        with urllib.request.urlopen(P+"?"+urllib.parse.urlencode(args),timeout=10) as r:
            raw=r.read(65537)
        if len(raw)>65536: return d,{"status":"cap"}
        z=json.loads(raw)
        if "error" in z:return d,{"status":"rpc_error","code":z["error"].get("code")}
        rr=z["result"];a=rr["trades"]
        b=[r for r in a if t<=r.get("timestamp",-1)<t+600000 and re.fullmatch(r"BTC-[^-]+-[^-]+-[CP]",r.get("instrument_name",""))]
        return d,dict(status="ok",seen=len(a),in_window_btc=len(b),has_more=rr.get("has_more"),
                      arrival_field=any("local_timestamp" in r or "receive_timestamp" in r for r in b))
    except urllib.error.HTTPError as e:return d,{"status":"http","code":e.code}
    except (OSError,ValueError,KeyError) as e:return d,{"status":type(e).__name__}
with ThreadPoolExecutor(max_workers=3) as pool:
    print(json.dumps(dict(pool.map(probe,DATES)),sort_keys=True))

"""Public historical availability-clock qualification, no market outcomes."""
import argparse,json,math
from datetime import date,timedelta,datetime,timezone
from hashlib import sha256
from pathlib import Path
from research.s3r_d1 import krakenpage_d1_271 as fetcher
PROTOCOL="4cb6718f76bcc90168ae47a6ea7424193bccd3a4"
URL="https://community-api.coinmetrics.io/v4/timeseries/asset-metrics?assets=usdc%2Cusdt_eth&metrics=AssetEODCompletionTime&frequency=1d&start_time=2019-01-01&end_time=2021-12-29&page_size=10000"
START,END=date(2019,1,1),date(2021,12,29)
def inspect(meta):
    if meta.get("next_page_url"): return {"status":"paginated"}
    count={a:{"rows":0,"present":0,"number":0,"string":0} for a in ("usdc","usdt_eth")}
    seen=set()
    lag={a:[] for a in count}
    revisions={a:0 for a in count}
    for r in meta["data"]:
        p=count[r["asset"]]
        t=r["time"]
        d=date.fromisoformat(t[:10])
        k=(r["asset"],d)
        assert START<=d<=END and k not in seen and t[10:].startswith("T00:00:00") and t.endswith("Z")
        seen.add(k)
        v=r.get("AssetEODCompletionTime")
        p["rows"]+=1
        p["present"]+=int(v is not None)
        p["number"]+=int(type(v) in (float,int))
        p["string"]+=int(type(v) is str)
        if v is not None:
            e=int(v)
            assert 0<e<4102444800
            start=int(datetime(d.year,d.month,d.day,tzinfo=timezone.utc).timestamp())
            lag[k[0]].append(e-start-86400)
            revisions[k[0]]+=int(e>=1640995200)
    def age(z):
        return dict(n=len(z),min_seconds=min(z) if z else None,max_seconds=max(z) if z else None,
                    before_end=sum(d<0 for d in z),within_24h_of_end=sum(0<=d<=86400 for d in z),
                    within_48h_of_end=sum(0<=d<=172800 for d in z))
    return dict(status="received",asset_counts=count,expected_per_asset=(END-START).days+1,
                after_2021_completion=revisions,delay_from_nominal_day_end={a:age(b) for a,b in lag.items()})
def run(out,network):
    h={"data":[dict(asset="usdc",time="2019-01-01T00:00:00Z",AssetEODCompletionTime="1")]}
    assert inspect(h)["asset_counts"]["usdc"]["present"]==1
    src=Path("stable_supply_sources"); src.mkdir(exist_ok=True)
    fetcher.URL=URL
    v=fetcher.fetch(src/"cm_erc20_completion_2019_2021.json",network)
    if isinstance(v,bytes):
        assert len(v)<=fetcher.CAP
        try: r=inspect(json.loads(v))
        except (KeyError,ValueError,TypeError,AssertionError): r={"status":"unqualified_schema"}
        r.update(bytes=len(v),source_sha256=sha256(v).hexdigest())
    else: r=v
    r.update(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
             source=URL,trained=False)
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(r,sort_keys=True,indent=2)+"\n")
    print(json.dumps(r,sort_keys=True))
if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--out",type=Path,required=True)
    p.add_argument("--fetch",action="store_true")
    a=p.parse_args()
    run(a.out,a.fetch)

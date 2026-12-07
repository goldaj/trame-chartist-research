"""Public historical token-supply qualification, no market outcomes."""
import argparse,json,math
from datetime import date,timedelta
from hashlib import sha256
from pathlib import Path
from research.s3r_d1 import krakenpage_d1_271 as fetcher
PROTOCOL="059eda980efbe7ba888e04be5e530e03a6c6febb"
URL="https://community-api.coinmetrics.io/v4/timeseries/asset-metrics?assets=usdc%2Cusdt_eth&metrics=SplyCur&frequency=1d&start_time=2019-01-01&end_time=2021-12-29&page_size=10000"
START,END=date(2019,1,1),date(2021,12,29)
def inspect(meta):
    if meta.get("next_page_url"): return {"status":"paginated"}
    tape={"usdc":{},"usdt_eth":{}}
    for r in meta["data"]:
        p=tape[r["asset"]]
        t=r["time"]
        d=date.fromisoformat(t[:10])
        assert t[10:]=="T00:00:00.000000000Z" or t[10:] in ("T00:00:00Z","T00:00:00.000Z")
        assert START<=d<=END and d not in p
        try: q=float(r["SplyCur"])
        except (ValueError,TypeError,KeyError): q=math.nan
        p[d]=q if math.isfinite(q) and q>0 else None
    ids={a:{d for d,v in s.items() if v is not None} for a,s in tape.items()}
    rep={}
    for a,s in tape.items():
        delta=[]
        for d in sorted(ids[a]):
            p=d-timedelta(days=1)
            if p in ids[a]: delta.append(math.log(s[d]/s[p]))
        rep[a]=dict(returned=len(s),positive=len(ids[a]),consecutive_changes=len(delta),
                    up=sum(x>0 for x in delta),down=sum(x<0 for x in delta))
    n=(END-START).days+1
    common=len(ids["usdc"]&ids["usdt_eth"])
    return dict(status="received",expected_per_asset=n,common=common,complete=common==n,asset_counts=rep)
def run(out,network):
    h={"data":[dict(asset="usdc",time="2019-01-01T00:00:00Z",SplyCur="1")]}
    assert inspect(h)["common"]==0 and inspect(h)["asset_counts"]["usdc"]["positive"]==1
    src=Path("stable_supply_sources"); src.mkdir(exist_ok=True)
    fetcher.URL=URL
    v=fetcher.fetch(src/"cm_erc20_supply_2019_2021.json",network)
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

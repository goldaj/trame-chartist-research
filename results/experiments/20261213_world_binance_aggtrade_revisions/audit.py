from pathlib import Path
import collections,csv,hashlib,io,json,re,sys,zipfile
f=Path(sys.argv[1]);sha=hashlib.sha256(f.read_bytes()).hexdigest()
assert sha=="785419ea3bf9d5af6d75d1d49a5c7df735fff144f4a8572f4df26f95a9aeb7a4"
with zipfile.ZipFile(f) as z:
    assert z.getinfo("2022-04-21_aggregate_trade_updates.csv").file_size<100000
    rows=list(csv.DictReader(io.StringIO(z.read("2022-04-21_aggregate_trade_updates.csv").decode("utf-8-sig"))))
m=re.compile(r"data/spot/(daily|monthly)/aggTrades/([^/]+)/[^/]*-aggTrades-(\d{4})-\d\d(?:-\d\d)?\.zip")
paths={};scope=collections.Counter();assets=collections.Counter(); y=collections.Counter()
for row in rows:
    a=m.fullmatch(row["File Path"].strip())
    if not a:continue
    fr,sym,year=a.groups()
    if int(year)>=2022:continue
    old=row["Original File Checksum"].split()[0]
    new=row["New File Checksum"].split()[0]
    assert re.fullmatch(r"[a-f0-9]{64}",old) and re.fullmatch(r"[a-f0-9]{64}",new)
    paths[row["File Path"].strip()]=(old,new)
    scope[fr]+=1;y[year]+=1;assets[sym]+=1
print(json.dumps(dict(pre2022_paths=len(paths),per_scope=dict(scope),years=dict(y),assets=len(assets),btc_usdt=assets["BTCUSDT"],
    btc_base={k:n for k,n in sorted(assets.items()) if k.startswith("BTC")},
    selected_daily_matches=sum(k.startswith("data/spot/daily/aggTrades/BTCUSDT/") and "-2019-" in k for k in paths)),indent=2))

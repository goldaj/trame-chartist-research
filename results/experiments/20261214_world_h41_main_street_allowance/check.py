import csv, sys, json, hashlib
from pathlib import Path
from datetime import date
f=Path(sys.argv[1])
with f.open() as x: a,b=list(csv.DictReader(x))
keys=list(a)[3:]
assert all(abs(int(r['asset_purchases_net'])+int(r['treasury_and_other_assets'])-int(r['total']))<=1 for r in (a,b))
change={k:int(b[k])-int(a[k]) for k in keys}
pct={k:round(100*change[k]/int(a[k]),5) for k in keys}
print(json.dumps(dict(deltas_usd_million=change,pct=pct,days_from_allowance_basis_to_release=(date.fromisoformat(b['release_utc'][:10])-date.fromisoformat(b['allowance_basis'])).days,sha256=hashlib.sha256(f.read_bytes()).hexdigest())))

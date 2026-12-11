import csv,zipfile,io,json,sys
from collections import defaultdict,Counter
from decimal import Decimal
for f in sys.argv[1:]:
    with zipfile.ZipFile(f) as z:
        rows=list(csv.DictReader(io.StringIO(z.read(z.namelist()[0]).decode())))
    assert all(r["create_time"][:10]<"2022-01-01" for r in rows)
    d=defaultdict(list)
    for x in rows:d[x["create_time"]].append(x)
    checks=Counter()
    for items in d.values():
        if len(items)<=1:continue
        checks["duplicate_groups"]+=1
        for k in ("sum_open_interest","sum_open_interest_value","count_long_short_ratio"):
            checks[k+"_different"]+=len({Decimal(x[k]) for x in items if x[k] not in ("","None","null")})>1
        checks["all_exact_strings"]+=all(x==items[0] for x in items)
    print(f.split("/")[-1],json.dumps(dict(checks)))

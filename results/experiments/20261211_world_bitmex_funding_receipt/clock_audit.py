from collections import defaultdict, Counter
import csv,gzip,sys,json
for path in sys.argv[1:]:
    by=defaultdict(list);future=Counter()
    with gzip.open(path,'rt') as f:
        for x in csv.DictReader(f):
            r,t,settle=[int(x[k]) for k in ('local_timestamp','timestamp','funding_timestamp')]
            future['exchange_after_receipt']+=t>r
            future['same_timestamp']+=t==r
            future['settle_after_receipt']+=settle>r
            future['rows']+=1
            by[settle].append((r,x['funding_rate'],x['predicted_funding_rate']))
    summary=[]
    for s,rows in sorted(by.items()):
        summary.append(dict(n=len(rows),first_before_minutes=round((s-min(r[0] for r in rows))/6e7,2),funding_distinct=len({r[1] for r in rows}),forecast_distinct=len({r[2] for r in rows})))
    print(json.dumps(dict(receipts=dict(future),funding_intervals=summary)))

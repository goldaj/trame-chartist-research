"""Small as-of source audit, not a feature backtest."""
import concurrent.futures,csv,io,json,sys,urllib.request
from datetime import date,timedelta
from pathlib import Path
src=Path(sys.argv[1])
a=json.loads(src.read_text())['commits']
sample=['2021-06-02','2021-06-28','2021-06-30','2021-07-01','2021-07-12']
def actual(day):
 t,sha,signed=a[day][0]
 url=f'https://raw.githubusercontent.com/jedsonpinto/data/{sha}/csv/btc.csv'
 try:
  with urllib.request.urlopen(url,timeout=10) as f:raw=f.read(16_000_001)
  assert len(raw)<=16_000_000
  reader=csv.DictReader(io.StringIO(raw.decode('utf-8-sig')))
  key=next(x for x in ('time','date') if x in reader.fieldnames)
  last=max(row[key][:10] for row in reader)
  assert last<'2022-01-01'
  return dict(day=day,t=t,sha=sha,last_observation=last,dated_day_lag=(date.fromisoformat(day)-date.fromisoformat(last)).days)
 except OSError as e:return dict(day=day,sha=sha,error=type(e).__name__)
with concurrent.futures.ThreadPoolExecutor(5) as pool:
 actual_rows=list(pool.map(actual,sample))
first,last=[date.fromisoformat(v) for v in (min(a),max(a))]
out={}
for i in range(1,(last-first).days+2):
 d=first+timedelta(days=i)
 prev=max(x for x in a if x<d.isoformat())
 age=(d-date.fromisoformat(prev)).days
 out[age]=out.get(age,0)+1
print(json.dumps(dict(samples=actual_rows,vintage_age_by_days=out,cutoff_count=sum(out.values())),indent=2))

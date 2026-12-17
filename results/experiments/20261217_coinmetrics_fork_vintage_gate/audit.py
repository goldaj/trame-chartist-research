"""Audit immutable historical source copies. No trading labels or reserve."""
import csv, io, json, hashlib, urllib.request, concurrent.futures
from datetime import date, timedelta
from decimal import Decimal
revs=[
 ('sunshineluyao/data','7f8ce93ef93183eb9a6937725e0af4e528b88772','2020-07-28','2020-07-29'),
 ('shphrd/data','cd4072f40347a21261b4bdc8bd8f0c0e17f1a779','2021-04-01','2021-04-02'),
 ('BonnieAo/data','f16b992f73d5e9b98bc2befae65100303575fdc1','2021-04-16','2021-04-17'),
 ('JeJe620/data','bb33559b04778cdcf51e8f6e61d3425176709f25','2021-05-25','2021-05-26'),
 ('jedsonpinto/data','b47f0cb2d1c8f169945374737e05b13e7c82ba44','2021-07-12','2021-07-12'),
]
metrics=('TxCnt','AdrActCnt','BlkCnt','FeeTotNtv','HashRate')
def one(rev):
 repo,sha,day,fork=rev
 url=f'https://raw.githubusercontent.com/{repo}/{sha}/csv/btc.csv'
 with urllib.request.urlopen(url,timeout=12) as res: raw=res.read(16_000_001)
 assert len(raw) <= 16_000_000
 reader=csv.DictReader(io.StringIO(raw.decode('utf-8-sig')))
 cols=tuple(k for k in metrics if k in reader.fieldnames)
 time=next(x for x in ('time','date') if x in reader.fieldnames)
 vals={}
 all_days=[]
 for r in reader:
  key=r[time][:10]
  all_days.append(key)
  if '2020-01-01'<=key<='2021-12-31':
   assert key not in vals
   vals[key]={k:Decimal(r[k]) if r[k] else None for k in cols}
 assert max(all_days)<'2022-01-01'
 return [dict(repo=repo,commit=sha,commit_day=day,fork_day=fork,sha256=hashlib.sha256(raw).hexdigest(),
              total_days=len(all_days),last_day=max(all_days),research_days=len(vals),columns=cols),vals]
with concurrent.futures.ThreadPoolExecutor(5) as pool:
 series=list(pool.map(one,revs))
pairs=[]
for i in range(len(series)-1):
 a,A=series[i];b,B=series[i+1]
 through=(date.fromisoformat(a['last_day'])-timedelta(days=2)).isoformat()
 common=sorted(x for x in A.keys()&B.keys() if x<=through)
 stats={}
 for k in set(a['columns'])&set(b['columns']):
  v=[(A[t][k],B[t][k]) for t in common if A[t][k] is not None and B[t][k] is not None]
  diffs=[abs(u-w) for u,w in v if u!=w]
  stats[k]=dict(comparable=len(v),changed=len(diffs),max_abs=str(max(diffs,default=Decimal(0))))
 pairs.append(dict(first=a['commit'],second=b['commit'],last_common_included=through,stats=dict(sorted(stats.items()))))
print(json.dumps(dict(snapshots=[s[0] for s in series],comparisons=pairs),indent=2))

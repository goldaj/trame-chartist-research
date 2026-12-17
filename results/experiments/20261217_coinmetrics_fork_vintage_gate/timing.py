"""Audit preserved daily commit metadata, not exchange or network receipt time."""
import urllib.request,json
from datetime import datetime,date,timedelta
url='https://api.github.com/repos/jedsonpinto/data/commits?path=csv/btc.csv&since=2021-06-01T00:00:00Z&until=2021-07-12T14:26:24Z&per_page=50'
def read():
 with urllib.request.urlopen(url,timeout=10) as f:
  a=json.load(f)
  assert 'rel="next"' not in f.headers.get('Link','')
 return a
rows=read()
days={}
for r in rows:
 dt=datetime.fromisoformat(r['commit']['committer']['date'].replace('Z','+00:00'))
 days.setdefault(dt.date().isoformat(),[]).append((dt.strftime('%H:%M:%S'),r['sha'],r['commit']['verification']['verified']))
start=date(2021,6,1); end=date(2021,7,12)
span=[(start+timedelta(days=i)).isoformat() for i in range((end-start).days+1)]
assert set(days)<=set(span)
alltimes=[v[0] for rows in days.values() for v in rows]
print(json.dumps(dict(expected_dates=len(span),count=len(rows),observed_dates=len(days),missing=sorted(set(span)-set(days)), earliest_time=min(alltimes),latest_time=max(alltimes),signed=sum(v[2] for rows in days.values() for v in rows),commits=dict(sorted(days.items()))),indent=2))

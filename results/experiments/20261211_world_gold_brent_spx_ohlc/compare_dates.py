from pathlib import Path
from datetime import datetime,timezone
from zoneinfo import ZoneInfo
import sys,json
def rows(sym):
 x=json.loads((Path(sys.argv[1])/f"{sym}.json").read_bytes())["chart"]["result"][0]
 tz=ZoneInfo(x["meta"]["exchangeTimezoneName"]); dates=[datetime.fromtimestamp(t,tz) for t in x["timestamp"]]
 assert len({d.date() for d in dates})==len(dates)
 return {t.date():t.strftime("%H:%M") for t in dates}
g,b,s=[rows(sym) for sym in ("GC=F","BZ=F","^GSPC")]
late=[{k for k,v in x.items() if v=="09:30"} for x in (g,b)]
print(json.dumps(dict(date_overlap_all=len(set(g)&set(b)&set(s)),differing_future_local_index_days=sum(g[k]!=b[k] for k in set(g)&set(b)),present_only_gold=len(set(g)-set(b)),indicator_timestamp_anomaly_overlap=len(late[0]&late[1])),indent=2))

from pathlib import Path
import sys,json,re,hashlib
from decimal import Decimal
from urllib.request import urlopen,Request
from urllib.parse import urlencode
from concurrent.futures import ThreadPoolExecutor
P=Path(sys.argv[1])
dates=["2021-12-01","2021-12-07","2021-12-09","2021-12-15","2021-12-16","2021-12-23"]
known={"2021-12-15":"6.9701","2021-12-16":"7.1603"}
def one(d):
 try:
  with urlopen(Request("https://alfred.stlouisfed.org/release?"+urlencode(dict(rid=386,rd=d)),headers={"Accept":"text/html"}),timeout=7) as h:b=h.read(600000)
  s=b.decode("utf8")
  assert re.search(r"<title>\s*GDPNow, Release Date: "+d+r" \| ALFRED \| St. Louis Fed\s*</title>",s)
  st=list(re.finditer(r'<input[^>]*value="GDPNOW"\s*>',s))
  assert len(st)==1
  ed=s.index('<tr class="series-pager-title">',st[0].end())
  t=s[st[0].start():ed]
  vals=re.findall(r'<span class="series-meta-obs-prd">\s*Q4 2021\s+([-+]?[0-9.]+)\s*</span>',t)
  assert len(vals)==1 and "Percent Change at Annual Rate" in t
  if d in known:assert vals[0]==known[d]
  (P/(d+".html")).write_bytes(b)
  return d,{"sha256":hashlib.sha256(b).hexdigest(),"Q4_2021_saar_pct":vals[0]}
 except Exception as e:return d,{"error":type(e).__name__,"status":getattr(e,"code",None)}
with ThreadPoolExecutor(max_workers=2) as pool:
 z=dict(pool.map(one,dates))
values={d:Decimal(x["Q4_2021_saar_pct"]) for d,x in z.items() if "Q4_2021_saar_pct" in x}
deltas=[dict(before=a,after=b,change_pp=str(values[b]-values[a])) for a,b in zip(dates,dates[1:]) if a in values and b in values]
print(json.dumps(dict(editions=z,adjacent=deltas),indent=2))

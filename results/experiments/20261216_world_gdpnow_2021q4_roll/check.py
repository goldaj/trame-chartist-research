from pathlib import Path
import sys,json,re,hashlib
from decimal import Decimal
from urllib.request import urlopen,Request
from urllib.parse import urlencode
from concurrent.futures import ThreadPoolExecutor
P=Path(sys.argv[1])
index=P/"index.html"
if not index.exists():
 with urlopen("https://alfred.stlouisfed.org/release?rid=386&soid=91&ob=rd&od=asc",timeout=8) as h:index.write_bytes(h.read(600000))
body=index.read_bytes()
a=sorted({b.decode() for b in re.findall(rb'data-release-date="(2021-(?:10|11)-[0-9]{2})"',body)})
dates=[d for d in a if d<"2021-10-28"][-2:]+[d for d in a if d>="2021-10-28"][:4]
assert len(dates)==6
known={}
def one(d):
 try:
  with urlopen(Request("https://alfred.stlouisfed.org/release?"+urlencode(dict(rid=386,rd=d)),headers={"Accept":"text/html"}),timeout=7) as h:b=h.read(600000)
  s=b.decode("utf8")
  assert re.search(r"<title>\s*GDPNow, Release Date: "+d+r" \| ALFRED \| St. Louis Fed\s*</title>",s)
  st=list(re.finditer(r'<input[^>]*value="GDPNOW"\s*>',s))
  assert len(st)==1
  ed=s.index('<tr class="series-pager-title">',st[0].end())
  t=s[st[0].start():ed]
  vals=re.findall(r'<span class="series-meta-obs-prd">\s*(Q[34] 2021)\s+([-+]?[0-9.]+)\s*</span>',t)
  assert len(vals)==1 and "Percent Change at Annual Rate" in t
  quarter,value=vals[0]
  (P/(d+".html")).write_bytes(b)
  return d,{"sha256":hashlib.sha256(b).hexdigest(),"quarter":quarter,"saar_pct":value}
 except Exception as e:return d,{"error":type(e).__name__,"status":getattr(e,"code",None)}
with ThreadPoolExecutor(max_workers=2) as pool:
 z=dict(pool.map(one,dates))
deltas=[]
for a,b in zip(dates,dates[1:]):
 if "quarter" not in z[a] or "quarter" not in z[b]:continue
 change=str(Decimal(z[b]["saar_pct"])-Decimal(z[a]["saar_pct"]))
 deltas.append({"before":a,"after":b,"same_quarter":z[a]["quarter"]==z[b]["quarter"],"arithmetic_gap_pp":change})
print(json.dumps(dict(index_sha256=hashlib.sha256(body).hexdigest(),dates=dates,editions=z,adjacent=deltas),indent=2))

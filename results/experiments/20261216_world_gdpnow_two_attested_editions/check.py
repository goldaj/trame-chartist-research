from pathlib import Path
import sys,json,re,hashlib
from decimal import Decimal
out={}
for d,path in zip(("2021-12-15","2021-12-16"),sys.argv[1:],strict=True):
 b=Path(path).read_bytes();s=b.decode("utf8")
 assert re.search(r"<title>\s*GDPNow, Release Date: "+d+r" \| ALFRED \| St. Louis Fed\s*</title>",s)
 st=list(re.finditer(r'<input[^>]*value="GDPNOW"\s*>',s))
 assert len(st)==1
 ed=s.index('<tr class="series-pager-title">',st[0].end())
 if not (st[0].start()<ed):raise ValueError("table")
 t=s[st[0].start():ed]
 vals=re.findall(r'<span class="series-meta-obs-prd">\s*Q4 2021\s+([-+]?[0-9.]+)\s*</span>',t)
 assert len(vals)==1 and "Percent Change at Annual Rate" in t
 out[d]={"sha256":hashlib.sha256(b).hexdigest(),"Q4_2021_saar_pct":vals[0]}
print(json.dumps({"editions":out,"delta_pp":str(Decimal(out["2021-12-16"]["Q4_2021_saar_pct"])-Decimal(out["2021-12-15"]["Q4_2021_saar_pct"]))},indent=2))

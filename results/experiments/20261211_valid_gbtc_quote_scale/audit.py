from datetime import datetime,timezone
from collections import defaultdict
from decimal import Decimal
import sys,json,hashlib
from pathlib import Path
src=Path(sys.argv[1]).read_bytes()
assert hashlib.sha256(src).hexdigest()=="b7411e0c43cb8bc9173e58402c2377f32d2bcffd98be35e87167d00370d02fd8"
a=json.loads(src)["chart"]["result"][0]
import csv
with open(sys.argv[2]) as f: sec={r['quarter']:(r['high'],r['low']) for r in csv.DictReader(f)}
assert len(sec)==8
groups=defaultdict(list)
for t,c in zip(a["timestamp"],a["indicators"]["quote"][0]["close"],strict=True):
    d=datetime.fromtimestamp(t,timezone.utc);assert d.year<2022
    groups[f"{d.year}Q{(d.month-1)//3+1}"].append(Decimal(str(c)))
ratios=[]
for k,v in sec.items():
    ours=groups[k]
    q=[x/Decimal(y) for x,y in zip((max(ours),min(ours)),v)]
    ratios+=q
    print(k,"ratios",[round(float(u),8) for u in q])
print("min max span",*[float(x) for x in (min(ratios),max(ratios),max(ratios)-min(ratios))])

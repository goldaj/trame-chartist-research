import re,sys
from datetime import date,timedelta
from collections import Counter
from pathlib import Path
import json
a,b=map(lambda x:Path(x).read_text(),sys.argv[1:])
def dates(s):return {d for x in s if (d:=date.fromisoformat(x)).year<2022}
r=dates(re.findall(r'^\s*(\d{4}-\d{2}-\d{2})\s*$',a.split("Release Dates:")[-1],re.M))
s=dates(re.findall(r'\bvalue=["\'](\d{4}-\d{2}-\d{2})["\']', b.split('id="form_selected_vintage_dates"')[1].split('</select>')[0]))
assert r and s
w={min(r)+timedelta(days=i) for i in range((max(r)-min(r)).days+1)}
print(json.dumps(dict(r=Counter(d.year for d in r),s=Counter(d.year for d in s),release_only=sorted(map(str,r-s)),vintage_only=sorted(map(str,s-r)),weekday=Counter(d.weekday() for d in r),missing=sorted(map(str,{d for d in w if d.weekday() in (1,3)}-r)),unexpected=sorted(map(str,{d for d in r if d.weekday() not in (1,3)})))))

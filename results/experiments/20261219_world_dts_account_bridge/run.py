from decimal import Decimal
from pathlib import Path
import hashlib,json,sys
raw=Path(sys.argv[1]).read_bytes()
obj=json.loads(raw)
dates=["2021-09-29","2021-09-30","2021-10-01","2021-10-04"]
labels=["Federal Reserve Account"]*2+["Treasury General Account (TGA)"]*2
data=obj["data"]; assert len(data)==obj["meta"]["total-count"] and {r["record_date"] for r in data}==set(dates)
pick=[]
for date,label in zip(dates,labels):
 rows=[r for r in data if r["record_date"]==date and r["account_type"] in labels]
 assert len(rows)==1 and rows[0]["account_type"]==label
 r=rows[0]; bounds=tuple(Decimal(r[k]) for k in ("open_today_bal","close_today_bal"))
 assert all(x.is_finite() for x in bounds)
 pick.append(bounds)
print(json.dumps({"sha256":hashlib.sha256(raw).hexdigest(),"row_count":len(data),"dates":dates,"chosen_label":labels,"fields_finite":8,
 "open_equals_previous_close":[b[0]==a[1] for a,b in zip(pick,pick[1:])]},indent=2))

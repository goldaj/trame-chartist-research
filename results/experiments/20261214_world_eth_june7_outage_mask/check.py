from datetime import datetime,timezone
from pathlib import Path
import hashlib,json,sys
def ms(t):return int(datetime.fromisoformat(t).replace(tzinfo=timezone.utc).timestamp()*1000)
p=Path(sys.argv[1]);raw=p.read_bytes()
assert hashlib.sha256(raw).hexdigest()=="af66b1588877c9b0081853f03ad0c8af0aac6c03a1c92ff0b57054e689bf0b5a"
rows={r[0]:r for r in json.loads(raw)}; H=3600000
a,b=ms("2019-06-07T20:00"),ms("2019-06-07T22:15")
duration={k for k,r in rows.items() if r[6]-k==H-1}
closed={k for k in rows if k<b and k+H>a}
table=[]
for k in range(a-H,a+4*H,H):
 r=rows[k]
 table.append(dict(hour_utc=datetime.fromtimestamp(k/1000,timezone.utc).hour,offset_ms=r[6]-k,no_trade=r[8]==0,
  suspension_overlap_minutes=max(0,min(k+H,b)-max(k,a))//60000))
def day(keep):return sum(all(k in keep for k in range(o-25*H,o-H,H)) for o in range(ms('2019-06-01'),ms('2019-07-01'),24*H))
print(json.dumps({'hours':table,'duration_only':day(duration),'exclude_announced_overlap':day(duration-closed)}))

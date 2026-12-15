from datetime import datetime, time, timedelta, timezone
from zoneinfo import ZoneInfo
from decimal import Decimal
import json
# Numeric transcription, page 1, three monthly SAAR columns, p and r as printed.
# Each row: month, initial/revised marker, total, revolving, non-revolving.
edits=[
 ("2021-09-08",[("2021-05","r","9.9","11.6","9.4"),("2021-06","r","10.6","22.3","7.2"),("2021-07","p","4.7","6.7","4.1")]),
 ("2021-10-07",[("2021-06","r","10.7","22.4","7.3"),("2021-07","r","4.8","7.0","4.1"),("2021-08","p","4.0","3.6","4.1")]),
 ("2021-11-05",[("2021-07","r","4.6","6.8","4.0"),("2021-08","r","3.8","3.4","4.0"),("2021-09","p","8.3","11.8","7.2")]),
 ("2021-12-07",[("2021-08","r","3.7","3.8","3.7"),("2021-09","r","7.7","11.7","6.5"),("2021-10","p","4.6","7.8","3.7")]),
]
def sig(x):return int(x>0)-int(x<0)
def delta(z):return Decimal(z[3])-Decimal(z[4])
def ts(d):
    return datetime.combine(d,time(15),ZoneInfo('America/New_York')).astimezone(timezone.utc)
O={}; first={}
for d,s in edits:
    H=ts(datetime.fromisoformat(d).date())
    w=[x[0] for x in s]
    assert len(set(w))==3 and int(w[2][-2:])-int(w[0][-2:])==2 and [x[1] for x in s]==['r','r','p']
    a=s[-1]; b=s[-2]; first[a[0]]=a
    O[d]=dict(
      pdf=f'https://www.federalreserve.gov/releases/g19/{d.replace("-","")}/g19.pdf',
      scheduled_utc=H.isoformat(),
      earliest_H1=(H+timedelta(hours=1)).isoformat(),
      earliest_D1=(H+timedelta(days=1)).replace(hour=0).isoformat(),
      columns=s, annual_rate_spread_pp=str(delta(a)),
      total_growth_direction_vs_previous_same_edition=sig(Decimal(a[2])-Decimal(b[2])),
      observation_days_since_period_end=(H.date()-(datetime.fromisoformat(w[2]+"-01")+timedelta(days=32)).replace(day=1).date()).days+1)
assert [v['scheduled_utc'][11:16] for v in O.values()]==['19:00','19:00','19:00','20:00']
follow={}
for m,a in first.items():
    later=[(d,r) for d,s in edits for r in s if r[0]==m and r[1]=='r']
    if not later:continue
    follow[m]=dict(vintages=[dict(release=d, spread_pp=str(delta(z)), growth_revision_pp=[str(Decimal(x)-Decimal(y)) for x,y in zip(z[2:],a[2:])],
                                  spread_inverted=(sig(delta(z))*sig(delta(a))==-1)) for d,z in later])
print(json.dumps(dict(editions=O,followup=follow),indent=2))

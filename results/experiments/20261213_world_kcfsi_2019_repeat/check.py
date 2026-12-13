from datetime import date,datetime,timedelta,timezone
from zoneinfo import ZoneInfo
from decimal import Decimal as D

rows=[
("2019-04-30","2019-05-08","-.36","-.32","-.48","-.04","-.12","-.03","-.16"),
("2019-05-31","2019-06-10","-.48","-.45","-.42",".02",".01",".08",".03"),
("2019-06-30","2019-07-09","-.42","-.42","-.37",".05",".00","-.02",".05"),
("2019-07-31","2019-08-08","-.37","-.37","-.55","-.06","-.12","-.05","-.18"),
]
last=None
for end,pub,old,cur,new,y,asset,vix,total in rows:
    a,b=date.fromisoformat(end),date.fromisoformat(pub)
    o,f,n,s,v,x,t=map(D,(old,cur,new,y,asset,vix,total))
    assert last is None or o==last
    assert n-f==t and abs(t-s-v)<=D(".01")
    avail=datetime.combine(b+timedelta(days=1),datetime.min.time(),ZoneInfo("America/Chicago")).astimezone(timezone.utc)
    print(end,(b-a).days,avail.isoformat(),f-o,n-o,t,round(100*x/t,2))
    last=n

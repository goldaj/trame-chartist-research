from datetime import date,datetime,timedelta,timezone
from zoneinfo import ZoneInfo
from decimal import Decimal as D

rows=[
("2020-02-29","2020-03-10","-.59","-.60","-.41",".03",".15",".12",".19"),
("2020-03-31","2020-04-09","-.41","-.42","2.07",".90","1.59",".77","2.49"),
("2020-04-30","2020-05-11","2.07","2.12","1.64","-.06","-.43","-.33","-.48"),
("2020-05-31","2020-06-09","1.64","1.66",".88","-.30","-.47","-.21","-.78"),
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

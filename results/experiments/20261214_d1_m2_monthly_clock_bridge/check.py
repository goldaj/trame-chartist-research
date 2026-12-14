from decimal import Decimal as D
from datetime import datetime,timezone
from zoneinfo import ZoneInfo
def g(a,b): return 100*(D(b)/D(a)-1)
a,b,c,d,e='19088.8','19394.6','19145.8','19400.1','19669.8'
print({'jan_first':g(a,b),'jan_march':g(c,d),'feb_march':g(d,e),'feb_naive':g(b,e),
       'accel_same':g(d,e)-g(c,d),'accel_naive':g(b,e)-g(a,b)})
for m,d,h,j in [(2,11,16,30),(2,23,13,0),(3,23,13,0)]:
    z=datetime(2021,m,d,h,j,tzinfo=ZoneInfo('America/New_York'))
    print(z.astimezone(timezone.utc).isoformat())
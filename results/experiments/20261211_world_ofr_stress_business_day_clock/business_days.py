from datetime import date,timedelta

def after(start, hol):
    d=date.fromisoformat(start);left=2
    while left:
        d+=timedelta(days=1)
        if d.weekday()<5 and d.isoformat() not in hol:left-=1
    return d.isoformat()

for d,holiday,a,b in [('2020-10-08','2020-10-12','2020-10-12','2020-10-13'),('2020-11-09','2020-11-11','2020-11-11','2020-11-12')]:
    assert after(d,set())==a and after(d,{holiday})==b
    print(d,a,b)

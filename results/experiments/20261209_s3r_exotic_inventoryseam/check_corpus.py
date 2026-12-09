"""Verify the assembled vintage Census calendar without market data."""
from datetime import datetime,timedelta
from pathlib import Path
import json
p=Path(__file__).with_name("corpus.json")
data=json.loads(p.read_text());rows=data["rows"]
assert len(rows)==63
assert data["omitted"]==["2018-11","2019-01","2019-02"]
dates=[];old=None
for r in rows:
    y,m=map(int,r["period"].split("-"))
    t=datetime.fromisoformat(r["utc"].replace("Z","+00:00"))
    dates.append(r["period"])
    assert t.year<2022 and (old is None or t>old)
    assert r["days_since_prior"]==(None if old is None else (t.date()-old.date()).days)
    end=(t.replace(year=y,month=m,day=28)+timedelta(days=4)).replace(day=1).date()-timedelta(days=1)
    assert r["days_since_period_end"]==(t.date()-end).days
    assert r["first_h1_utc"]==(t.replace(minute=0)+timedelta(hours=1)).isoformat().replace("+00:00","Z")
    assert r["first_d1_utc"]==(t.date()+timedelta(days=1)).isoformat()
    assert abs(sum(r["current_usd_m"][2:])-r["current_usd_m"][1])<=1
    assert r["partition"]==("train" if t.year<2017 else "monitor")
    old=t
whole=[f"{(2016*12+5+i)//12}-{(2016*12+5+i)%12+1:02}" for i in range(66)]
assert dates==[x for x in whole if x not in data["omitted"]]
assert sum(x["partition"]=="train" for x in rows)==6
assert max(x["days_since_prior"] or 0 for x in rows)==91
assert sum(x["current_pct"][2]*x["current_pct"][3]<0 for x in rows)==16
assert [x["period"] for x in rows if x["wholesale_known_duplicate"]]==["2018-12"]
print("63 first editions, 6 TRAIN, 57 MONITOR, 3 known omissions")

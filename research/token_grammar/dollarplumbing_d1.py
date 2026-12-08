"""Convert date-only BIS releases to conservative daily gates."""
from datetime import date, datetime, time, timedelta, timezone
from zoneinfo import ZoneInfo
import json
ROWS=[
    ("2020-06-30","2020-10-26"),
    ("2020-09-30","2021-01-28"),
    ("2020-12-31","2021-04-27"),
    ("2021-03-31","2021-07-28"),
    ("2021-06-30","2021-10-27"),
]
def gate(day):
    cutoff=datetime.combine(day+timedelta(days=2),time(0),ZoneInfo("Europe/Zurich")).astimezone(timezone.utc)
    return cutoff.date()+timedelta(days=int(cutoff.time()!=time(0)))
if __name__=="__main__":
    assert str(gate(date(2021,1,28)))=="2021-01-30"
    assert str(gate(date(2021,4,27)))=="2021-04-29"
    print(json.dumps([dict(reference=a,publication=b,first_origin_utc=str(gate(date.fromisoformat(b))),
                           days_after_reference=(date.fromisoformat(b)-date.fromisoformat(a)).days) for a,b in ROWS],indent=2))

"""D1-430: reproducible UTC daily gate for Canadian rate announcements."""
from datetime import date, datetime, time, timedelta, timezone
from decimal import Decimal
from hashlib import sha256
import json
from pathlib import Path
from zoneinfo import ZoneInfo
PROTOCOL="4aa2af775ee70010d7e9a37069fb307fd3b00865"
ET=ZoneInfo("America/Toronto")
HOST="https://www.bankofcanada.ca"
EVENTS=[
 ("2017-07-12","0.75",25,"/2017/07/fad-press-release-2017-07-12/","/2016/07/boc-2017-schedule-fad-mpr-releases/","/wp-content/uploads/2017/08/wfs110817.pdf#page=5"),
 ("2020-03-04","1.25",-50,"/2020/03/fad-press-release-2020-03-04/","/2019/07/bank-canada-publishes-2020-schedule-policy-interest-rate-announcements-release-mpr-other-major-publications/",""),
 ("2020-03-27","0.25",-50,"/2020/03/press-release-2020-03-27/",None,"/rates/interest-rates/canadian-interest-rates/?ByDate_frequency=daily&dFrom=2020-01-01&dTo=2024-09-03&lookupPage=lookup_canadian_interest.php&rangeMonthlyValue=1&rangeType=dates&rangeValue=1&rangeWeeklyValue=1&series%5B0%5D=LOOKUPS_V39079&startRange=2014-09-03&submit_button=Submit")]
def gate(d):
    # The complete local calendar day after the notice must have elapsed.
    lower=datetime.combine(d+timedelta(days=2),time(),ET).astimezone(timezone.utc)
    z=lower.replace(hour=0,minute=0,second=0,microsecond=0)
    return lower,z+timedelta(days=z<lower)
def run(cache):
    records=[]
    for d,level,bp,notice,schedule,official_lookup in EVENTS:
        day=date.fromisoformat(d);lower,z=gate(day)
        url=HOST+f"/valet/observations/V39079/json?start_date={d}&end_date={d}"
        p=cache/(d+".json");check=None
        if p.exists():
            raw=p.read_bytes();data=json.loads(raw)["observations"]
            assert len(data)==1 and data[0]["d"]==d
            assert Decimal(data[0]["V39079"]["v"])==Decimal(level)
            check=sha256(raw).hexdigest()
        assert z>=lower>datetime.combine(day+timedelta(days=1),time(),ET)
        records.append(dict(notice=HOST+notice,date=d,announced_rate_percent=level,change_bp=bp,
          calendar=HOST+schedule if schedule else None,
          planned_utc=datetime.combine(day,time(10),ET).astimezone(timezone.utc).isoformat() if schedule else None,
          first_observed_utc=None,avoids_premarket_before=lower.isoformat(),first_origin_utc=z.isoformat(),
          official_lookup=HOST+official_lookup if official_lookup else None,
          valet_url=url,valet_payload_sha256=check))
    assert gate(date(2020,3,7))[0].hour==4 and gate(date(2020,10,31))[0].hour==5
    return dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),records=records,market_models_fitted=0)
if __name__=="__main__":
    import sys
    print(json.dumps(run(Path(sys.argv[1])),indent=2,sort_keys=True))

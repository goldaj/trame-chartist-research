"""Reproduce the calendar conventions; no observations are used."""
from datetime import date, datetime, time, timedelta, timezone
import json
from zoneinfo import ZoneInfo
UTC=timezone.utc

def availability(d):
    return datetime.combine(d+timedelta(days=2),time(0),UTC)

def nyclose(d,early=False):
    return datetime.combine(d,time(13 if early else 16),
                            ZoneInfo("America/New_York")).astimezone(UTC)

def report():
    editions=[date(2019,3,5),date(2019,4,3),date(2019,5,3)]
    gate=list(map(availability,editions))
    assert gate[0].isoformat()=="2019-03-07T00:00:00+00:00"
    assert nyclose(date(2019,3,8)).hour==21
    assert nyclose(date(2019,3,11)).hour==20
    assert nyclose(date(2019,11,29),early=True).hour==18
    spans=[int((b-a).total_seconds()//3600) for a,b in zip(gate,gate[1:])]
    assert spans==[696,720]
    return dict(edition_dates=[d.isoformat() for d in editions],conservative_gates=[x.isoformat() for x in gate],
                distinct_editions=len(editions),elapsed_hours_between=spans,calendar_assertions=5,
                observations_used=0,btc_fit=False,protocol="39675681b1d4bf7d9c1e89c25af1cea1b5039632")

if __name__=="__main__":
    print(json.dumps(report(),indent=2,sort_keys=True))

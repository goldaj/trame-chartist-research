"""Replay the eight fixed DOL publication clock checks, without fetching or fitting."""
from datetime import datetime, timezone, timedelta
from zoneinfo import ZoneInfo
from hashlib import sha256
from pathlib import Path
import json
PROTOCOL="3b28f9c7250ef176e282e3854b2f18ab9347a1e7"
SAMPLE=[["2019-01-03","20190008"],["2019-01-31",None],["2019-12-05",None],["2019-12-26","20192248"],["2021-01-07",None],["2021-01-28",None],["2021-12-02",None],["2021-12-30",None]]
def report():
    rows=[]
    for date,alternate in SAMPLE:
        dt=datetime.fromisoformat(date)
        assert dt.weekday()==3
        key=dt.strftime("%m%d%y")
        direct=f"https://oui.doleta.gov/press/{dt.year}/{key}.pdf#page=1"
        url=direct if alternate is None else f"https://www.dol.gov/sites/dolgov/files/OPA/newsreleases/ui-claims/{alternate}.pdf#page=1"
        clock=dt.replace(hour=8,minute=30,tzinfo=ZoneInfo("America/New_York")).astimezone(timezone.utc)
        d1=(clock+timedelta(days=1)).replace(hour=0,minute=0)
        rows.append(dict(publication_date=date,verified_embargo_utc=clock.isoformat(),
           first_d1_after_conservative_one_hour=d1.isoformat(),direct_pattern_verified=alternate is None,
           tested_direct_url=direct,verified_url=url))
    assert len({x["publication_date"] for x in rows})==8
    return dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      annual_complete_coverage_verified=None, verified_direct_samples=sum(x["direct_pattern_verified"] for x in rows),
      verified_original_samples=len(rows), official_interval_example={
       "2017":"https://oui.doleta.gov/press/2017/070617.pdf#page=1",
       "2018":"https://oui.doleta.gov/press/2018/072618.pdf#page=1",
       "2020":"https://oui.doleta.gov/press/2020/041620.pdf#page=1"},
      list_access="HTML archive shows month/year controls but no annual links exposed in text view; bounded direct request timed out; filtered press pages inaccessible in direct open",
      source_clock="Printed 08:30 Eastern, not independently logged public reception",
      rows=rows)
if __name__=="__main__":
    print(json.dumps(report(),indent=2,sort_keys=True))


"""D1-573: replay the manually transcribed institutional first-press values."""
from datetime import datetime,timedelta,timezone
from hashlib import sha256
from pathlib import Path
from zoneinfo import ZoneInfo
import json
P="179cd1b01defbb446ecb5b4d448df6e2808bec6d"
BASE="https://www.newyorkfed.org/newsevents/news/research/2021/"
# Tenths of a percentage point. Flags use text directions, not inferred point estimates.
DATA=[
 ("2021-08","2021-09-13",52,40,1,1,198,200),
 ("2021-09","2021-10-12",53,42,0,-1,198,201),
 ("2021-10","2021-11-08",57,42,1,1,198,200),
 ("2021-11","2021-12-13",60,40,1,1,197,199),
]
# release survey month, referred survey month, horizon years, quoted median
REPRINT=[("2021-09","2021-08",3,40),("2021-11","2021-10",1,57),
         ("2021-11","2021-10",3,42),("2021-11","2021-09",3,42)]
def gate(d):
    end=datetime.fromisoformat(d).replace(tzinfo=ZoneInfo("America/New_York"))+timedelta(days=1)
    u=end.astimezone(timezone.utc)
    return u,(u+timedelta(days=1)).replace(hour=0,minute=0,second=0)
def main():
    obs={m:{1:short,3:long} for m,d,short,long,*_ in DATA}
    dts={m:d for m,d,*_ in DATA}
    assert [gate(d)[0].hour for d in dts.values()]==[4,4,5,5]
    assert all(prev<cur and x==obs[prev][h] for cur,prev,h,x in REPRINT)
    r=[];prior=None
    for m,d,a,b,u,v,la,lb in DATA:
        late,first=gate(d)
        assert late<first and str(first.date())<"2022-01-01" and m<d[:7]
        slope=a-b
        delta=None if prior is None else slope-prior
        r.append(dict(month=m,release_date_ny=d,source=BASE+d.replace("-",""),median_lines=[la,lb],
          conservative_latest_midnight_utc=late.isoformat(),gate_d1=first.isoformat(),
          inflation_medians_tenths=[a,b],uncertainty_directions=[u,v],
          slope_tenths=slope,slope_change_tenths=delta))
        prior=slope
    print(json.dumps(dict(protocol=P,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      releases=r,reprinted_medians=REPRINT,matching_reprints=len(REPRINT),
      known_commodity_revision=dict(reported_date="2021-09-13",effective_from="2020-10",not_proof_of_headline_revision=True),
      releases_count=len(r),six_day_upper_bound_before_fit=6*len(r),six_day_upper_bound_with_previous_control=6*(len(r)-1),
      possible_monthly_releases_2017_to_2021_upper_bound=60,reserve_opened=False,no_fit=True,exact_release_hour_confirmed=False),indent=2,sort_keys=True))
if __name__=="__main__":main()

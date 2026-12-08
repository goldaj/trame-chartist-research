"""H1-597: six DOL editions, observation week vs scheduled publication time."""
from hashlib import sha256
import json
from pathlib import Path
from datetime import datetime,date,time,timedelta,timezone
from zoneinfo import ZoneInfo
P="cfcec6bef2119dd24fe508a077e0d85a2d50e57f"
BASE="https://www.dol.gov/"
# edition, first week-end, insured week-end, initial first, initial change vs revised, prior old, prior new, insured signed change, source.
E=[
 ("2021-11-04","2021-10-30","2021-10-23",269,-14,281,283,-134,"newsroom/releases/eta/eta20211104#page=1"),
 ("2021-11-10","2021-11-06","2021-10-30",267,-4,269,271,59,"sites/dolgov/files/OPA/newsreleases/ui-claims/20212008.pdf#page=1"),
 ("2021-11-18","2021-11-13","2021-11-06",268,-1,267,269,-129,"sites/dolgov/files/OPA/newsreleases/ui-claims/20212033.pdf#page=1"),
 ("2021-11-24","2021-11-20","2021-11-13",199,-71,268,270,-60,"newsroom/releases/eta/eta20211124#page=1"),
 ("2021-12-02","2021-11-27","2021-11-20",222,28,199,194,-107,"sites/dolgov/files/OPA/newsreleases/ui-claims/20212092.pdf#page=1"),
 ("2021-12-09","2021-12-04","2021-11-27",184,-43,222,227,38,"newsroom/releases/eta/eta20211209#page=1"),
]
def sign(x):return (x>0)-(x<0)
def run(out):
    data=[];past=None
    for ds,first,ins,x,a,b,c,k,uri in E:
        d,u,v=map(date.fromisoformat,(ds,first,ins))
        assert x-c==a and (u-v).days==7
        embargo=datetime.combine(d,time(8,30),ZoneInfo("America/New_York")).astimezone(timezone.utc)
        gate=(embargo+timedelta(hours=1)).replace(minute=0)+timedelta(hours=1)
        assert past is None or past==b
        data.append(dict(edition=ds,source=BASE+uri,embargo_utc=embargo.isoformat(),gate_candidate_utc=gate.isoformat(),
           no_thursday=d.weekday()!=3,initial_delay_days=(d-u).days,insured_delay_days=(d-v).days,
           opposing_signs=a*k<0,initial_revision_1000=c-b,reversal_due_to_revision=sign(a)!=sign(x-b)))
        past=x
    assert data[0]["embargo_utc"].endswith("12:30:00+00:00") and data[1]["embargo_utc"].endswith("13:30:00+00:00")
    out.write_text(json.dumps(dict(protocol=P,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      evidence=data,qualified=len(data),non_thursdays=sum(x["no_thursday"] for x in data),
      opposing=sum(x["opposing_signs"] for x in data),sign_changes=sum(x["reversal_due_to_revision"] for x in data),
      absolute_revision_1000=sum(abs(x["initial_revision_1000"]) for x in data),
      historical_receipt_proven=False,trained=False),sort_keys=True,indent=2)+"\n")
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))

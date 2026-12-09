"""D1-803: audit transcribed public EIA revision metadata without price inputs."""
import json,sys

from datetime import date,datetime,time,timedelta,timezone
from hashlib import sha256
from pathlib import Path
from zoneinfo import ZoneInfo
PROTOCOL="4ef6f8f941c9a6c8fee63124ee30cbf92a8fdc39"
SOURCE="https://ir2.eia.gov/ngs/wngsrevaluation.pdf#page=11"
FAQ="https://ir.eia.gov/ngs/faqsamplechanges2018.html"
METHOD="https://ir.eia.gov/ngs/methodology.html"
EARLY="https://ir.eia.gov/ngs/wngsrevaluation_2017.pdf#page=16"
# EIA table 1: Friday, national Bcf, salt Bcf, nonsalt Bcf.
# A dash is None; do not infer one column from separately rounded subseries.
EVENTS={
 "2017-08-10":[("2017-06-30",10,9,None),("2017-07-07",9,9,None),("2017-07-14",10,11,None),
               ("2017-07-21",10,10,None),("2017-07-28",11,10,1),("2017-08-04",9,9,None)],
 "2018-06-21":[("2018-06-15",-4,None,-4)],
 "2018-09-10":[("2018-07-13",1,-1,1),("2018-07-20",1,-1,1),("2018-07-27",3,-3,3),
               ("2018-08-03",1,-4,3),("2018-08-10",1,-5,4),("2018-08-17",None,-5,4),
               ("2018-08-24",1,-5,4),("2018-08-31",1,-5,6)],
 "2019-03-14":[("2019-03-08",-4,None,-4)]}

def first_full_utc_day_after_local(d):
    et=ZoneInfo("America/New_York")
    lim=datetime.combine(d+timedelta(days=1),time(0,0),et).astimezone(timezone.utc)
    return (lim.date()+timedelta(days=1)).isoformat()

def run(out):
    n=nz=op=opp0=0;lat=[];es=[];pair=[]
    for stamp,rows in EVENTS.items():
        d=date.fromisoformat(stamp)
        outrow=dict(release=stamp,weekday=d.weekday(),first_full_utc_day=first_full_utc_day_after_local(d),weeks=[],differences=[])
        last=None
        for s,rev,salt,non in rows:
            g=date.fromisoformat(s);lag=(d-g).days
            assert g.weekday()==4 and lag>=6
            lat.append(lag);n+=1
            nz+=int(rev not in (0,None))
            conflict=(salt or 0)*(non or 0)<0
            op+=conflict
            opp0+=conflict and not rev
            if last:
                assert (g-last[0]).days==7
                dlt=(rev or 0)-(last[1] or 0)
                pair.append(dlt);outrow["differences"].append(dlt)
            outrow["weeks"].append(dict(week_ending=s,lead_days=lag,national_dash=rev is None,salt_nonsalt_opposed=conflict))
            last=(g,rev)
        es.append(outrow)
    assert n==16 and nz==15 and op==8 and opp0==1
    assert len(pair)==12 and sum(a!=0 for a in pair)==8
    assert [a["first_full_utc_day"] for a in es][2]=="2018-09-12"
    obj=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      evidence=[SOURCE,FAQ,METHOD,EARLY],pdf_acquisition="official indexed table; no local PDF hash",
      batches=es,affected_weeks=n,net_nonzero_weeks=nz,opposing_salt_nonsalt_weeks=op,
      opposing_when_national_dash=opp0,min_reference_lag=min(lat),max_reference_lag=max(lat),
      consecutive_difference_changed=sum(a!=0 for a in pair),consecutive_difference_total=len(pair),
      greatest_absolute_difference_bcf=max(map(abs,pair)),historic_machine_receipt_proven=False,trained=False)
    out.write_text(json.dumps(obj,indent=2,sort_keys=True)+"\n")
if __name__=="__main__":
    run(Path(sys.argv[1]))

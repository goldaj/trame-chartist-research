"""D1-806: documented clocks for EIA sampling-variability fields."""
from datetime import date,datetime,time,timedelta,timezone
from hashlib import sha256
import json,math,sys
from pathlib import Path
from zoneinfo import ZoneInfo
PROTOCOL="2e9cbf7b245d3675bffb06f9b8ec049cdc70b1c0"
SOURCES=[
 "https://ir.eia.gov/ngs/possiblesurveyerrors.html",
 "https://ir.eia.gov/ngs/possiblesurveyerrors.pdf#page=3",
 "https://ir.eia.gov/ngs/wngsrevaluation_2017.pdf#page=6",
 "https://www.eia.gov/todayinEnergy/detail.php?id=29712",
 "https://ir.eia.gov/ngs/faqcvtable.html",
]

def clocks(first,last,edition):
    a,b,p=map(date.fromisoformat,(first,last,edition))
    assert a.weekday()==b.weekday()==4 and p>b and (b-a).days%7==0
    z=ZoneInfo("America/New_York")
    lim=datetime.combine(p+timedelta(days=1),time(0),z).astimezone(timezone.utc)
    ready=lim.date()+timedelta(days=1)
    return dict(observed_reference_first=first,observed_reference_last=last,
                edition=edition,fridays_in_reference_range=(b-a).days//7+1,
                reference_to_edition_days=[(p-b).days,(p-a).days],
                conservative_day_utc=ready.isoformat())

def uncertainty(s1,s2,rho):
    return math.sqrt(s1*s1+s2*s2-2*s1*s2*rho)

def run(out):
    demo=clocks("2015-04-10","2015-11-13","2016-03-01")
    retro=clocks("2015-04-10","2017-01-13","2017-01-26")
    standard=clocks("2017-01-20","2017-01-20","2017-01-26")
    assert demo["fridays_in_reference_range"]==32
    assert standard["conservative_day_utc"]=="2017-01-28"
    assert date.fromisoformat(demo["conservative_day_utc"]).year==2016
    assert date.fromisoformat(standard["conservative_day_utc"]).year==2017
    se=2.9;delta=-119
    ci=[delta-1.96*se,delta+1.96*se]
    assert [round(x) for x in ci]==[-125,-113]
    synthetic={str(k):uncertainty(10.,10.,k) for k in (-1.,0.,1.)}
    assert synthetic["-1.0"]==20. and synthetic["1.0"]==0.
    z=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      evidence=SOURCES,research_example_2016=demo,history_released_in_2017=retro,weekly_start=standard,
      anchor_signed_change_bcf=delta,anchor_sampling_se_bcf=se,anchor_calculated_ci95_bcf=ci,
      ratio_abs_withdrawal_to_sampling_se=abs(delta)/se,synthetic_net_se_given_same_marginal_ses=synthetic,
      required_inputs_for_fit=["dated first values of weekly net storage change","dated SE of the same weekly net change"],
      native_rows_loaded=0,trained=False)
    out.write_text(json.dumps(z,indent=2,sort_keys=True)+"\n")
if __name__=="__main__":
    run(Path(sys.argv[1]))

"""Combine six previously published ECB audits; no imputation or market data."""
import argparse
from collections import Counter
from datetime import date,timedelta
from hashlib import sha256
import json
from pathlib import Path
CYCLES={2017:(340,"pages"),2018:(338,"pages"),2019:(328,"rows"),2020:(331,"regular"),2021:(334,"regular")}
PROTOCOL="8cc10396b02bc651ad8e5bfaddef0674bf1b0b55"

def pack(folder):
    pins={}
    def read(n):
        raw=(folder/f"daily{n}"/"metrics.json").read_bytes()
        pins[str(n)]=sha256(raw).hexdigest()
        return json.loads(raw)
    calendar=read(326)
    schedule={}
    for edition in ("1718","19","20_rev","21"):
        for y,rows in calendar["editions"][edition].items():
            schedule[int(y)]={v[0] for v in rows.values()}
    archive={}; events=[]; previous=None
    for year,(cycle,key) in CYCLES.items():
        doc=read(cycle)
        archive[year]=doc
        dated={d:v for d,v in doc[key].items() if d.startswith(str(year)+"-")}
        if set(dated)!=schedule[year] or len(dated)!=8:
            raise ValueError(f"calendar mismatch {year}")
        for d,row in sorted(dated.items()):
            decision=date.fromisoformat(d)
            simulated=(decision+timedelta(days=2)).isoformat()+"T00:00Z"
            assert row["first_simulated_origin"]==simulated
            triplet=next((row[k] for k in ("rate_triplet_mro_mlf_deposit_bp","triplet_mro_mlf_deposit_bp","rates_mro_mlf_deposit_bp") if k in row),None)
            delta=[a-b for a,b in zip(triplet,previous)] if triplet is not None and previous is not None else None
            previous=triplet
            pace=row.get("current_pace_billion_eur_monthly",row.get("app_current_explicit_billion"))
            facts={k:v for k,v in row.items() if k not in ("sha256","source","first_simulated_origin",
                "rate_triplet_mro_mlf_deposit_bp","triplet_mro_mlf_deposit_bp","rates_mro_mlf_deposit_bp")}
            events.append(dict(id="ECB-"+d,kind="regular",date=d,weekday=decision.strftime("%a"),
                first_simulated_origin=simulated,source=row["source"],sha256=row["sha256"],
                observed_rates_bp=triplet,delta_from_previous_regular_bp=delta,
                app_ongoing_billions_month=pace,source_cycle=cycle,facts=facts))
    emergency=archive[2020]["emergency"]
    prior_2016=archive[2017]["pages"]["2016-12-08"]
    assert sum(o["observed_rates_bp"] is None for o in events)==1
    assert sum(any(o["delta_from_previous_regular_bp"] or []) for o in events)==1
    assert emergency["envelope_eur_bn"]==750
    totals=[emergency["envelope_eur_bn"]]
    for e in events:
        extension=e["facts"].get("pepp_extension_and_total_eur_bn")
        if extension:
            increment,total=extension
            assert totals[-1]+increment==total
            totals.append(total)
    emergency_row=dict(id="ECB-"+emergency["formal_date"],kind="emergency",date=emergency["formal_date"],
        observed_rates_bp=None,delta_from_previous_regular_bp=None,
        first_simulated_origin=emergency["first_simulated_origin"],source=emergency["source"],sha256=emergency["sha256"],
        facts={"pepp_start_envelope_eur_bn":emergency["envelope_eur_bn"]},weekday="Wed",source_cycle=331)
    counts=dict(regular=len(events),emergency=1,context_only=1,pepp_envelope_timeline_eur_bn=totals,
        regular_weekdays=dict(Counter(o["weekday"] for o in events)),
        regular_triplets=sum(o["observed_rates_bp"] is not None for o in events),
        regular_delta_missing=sum(o["delta_from_previous_regular_bp"] is None for o in events),
        regular_explicit_app_pace_rows=sum(o["app_ongoing_billions_month"] is not None for o in events))
    return dict(cycle="D1-342",protocol=PROTOCOL,fit=False,calendar_pins=pins,counts=counts,
        events=sorted([*events,emergency_row],key=lambda o:o["date"]),context_2016_not_event=prior_2016,
        implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest())

if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("folder",type=Path)
    print(json.dumps(pack(p.parse_args().folder),indent=2,sort_keys=True))

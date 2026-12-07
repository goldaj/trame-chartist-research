"""H1-355: no-network budget and coverage check, based on fixed observed archives."""
import argparse,json
from datetime import date
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.s3r_exotic.tapecalendar_h1_310 import APART,HOURS_PER_DAY,date_plan

PROTOCOL="9d8c5e016e67cd14215d875e11db73b799838ced"
LOTS=(308,311,313,314,316,317,319,322,323,325,326,328,331,335,337,339,342,344,345,346,348,349,350,351,352,354)
CAP=192
M=2**20

def audit(root,out):
    calendar={str(t) for t in date_plan()}
    all_days={}
    failed={}
    pins={}
    charge=[]
    for lot in LOTS:
        s=(root/f"exotic{lot}/metrics.json").read_bytes()
        pins[str(lot)]=sha256(s).hexdigest()
        for d,z in json.loads(s)["days"].items():
            assert d in calendar and d not in all_days and d not in failed
            if z["status"]!="received":
                failed[d]=z["status"]
                continue
            p=root/"printclock_sources"/f"BTCUSDT-aggTrades-{d}.zip"
            raw=p.read_bytes()
            assert sha256(raw).hexdigest()==z["zip_sha256"] and len(raw)==z["zip_bytes"]<=8*M
            if lot!=308: charge.append(len(raw)/M)
            m=z["coverage"]
            if m["exact_all"]==m["hours_compared"]==24 and m["minutes_present"]==1440: all_days[d]=len(raw)/M
            else: failed[d]="insufficient_coverage"
    spent=sum(charge); left=CAP-spent
    tr=[v for d,v in all_days.items() if date.fromisoformat(d)<APART]
    ev=[v for d,v in all_days.items() if date.fromisoformat(d)>=APART]
    needed_tr=max(0,(720+HOURS_PER_DAY-1)//HOURS_PER_DAY-len(tr))
    needed_ev=max(0,10-len(ev))
    needed=needed_tr+needed_ev
    months=len({d[:7] for d in all_days if date.fromisoformat(d)>=APART})
    central=float(np.mean(charge))*needed
    q90=float(np.quantile(charge,.9))*needed
    pred=central<=left
    assert len(charge)<=len(all_days)+len(failed) and left>=0 and months>=2
    o=dict(protocol=PROTOCOL,lot_result_sha256=pins,train_days=len(tr),monitor_days=len(ev),monitor_months=months,
        origin_upper_bound={"train":HOURS_PER_DAY*len(tr),"monitor":HOURS_PER_DAY*len(ev)},
        new_valid_days_needed={"train":needed_tr,"monitor":needed_ev},charged_mib=spent,remaining_mib=left,
        failed=failed,successful_zip_mib=dict(sorted(all_days.items())),charged_success_mean=float(np.mean(charge)),
        future_mib_estimates=dict(mean=central,median=float(np.median(charge))*needed,q90=q90,
                 split_means=float(np.mean(tr))*needed_tr+float(np.mean(ev))*needed_ev),
        max_mean_mib_per_required_new_day=left/needed,
        nominal_projection_fits=pred,large_day_projection_fits=q90<=left,
        next_review_mib=192,trained=False,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest())
    o.update(maximum_cost_per_remaining_day=8, all_required_at_cap_mib=8*needed, all_required_at_cap_fits=8*needed<=left, next_single_date_worst_total_mib=spent+8, pre_review_margin_mib=192-spent)
    untested=[date.fromisoformat(d) for d in calendar-set(all_days)-set(failed)]
    rtr=sum(d<APART for d in untested); rev=len(untested)-rtr
    o.update(untested_days={"train":rtr,"monitor":rev},
             failures_still_tolerable={"train":rtr-needed_tr,"monitor":rev-needed_ev},
             calendar_possible=rtr>=needed_tr and rev>=needed_ev,
             next_dates=[str(z) for z in date_plan() if z in untested])
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(o,sort_keys=True,indent=2)+"\n")
    print(json.dumps({k:v for k,v in o.items() if k not in ("lot_result_sha256","successful_zip_mib")},sort_keys=True))

if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--root",type=Path,default=Path("."))
    p.add_argument("--out",type=Path,required=True)
    a=p.parse_args()
    audit(a.root,a.out)

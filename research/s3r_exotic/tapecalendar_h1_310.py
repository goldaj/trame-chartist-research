"""H1-310: freeze and audit a bounded research calendar, without downloads."""
import argparse,json
from datetime import date,timedelta
from hashlib import sha256
from pathlib import Path
PROTOCOL="8002b0a10938085558010779ff026ffe0e439888"
APART=date(2019,10,1)
START=date(2019,1,1)
END=date(2020,1,1)
HOURS_PER_DAY=23

def date_plan():
    days=[START+timedelta(days=n) for n in range((END-START).days)]
    a=[d for d in days if d.weekday()==3]
    # Sorting by ordinal occurrence in the month creates a spread across months.
    return sorted(a,key=lambda d:((d.day-1)//7,d.month))

def run(root,out):
    plan=date_plan()
    assert len(plan)==52 and len(set(plan))==52
    a=[d for d in plan if d<APART]; b=[d for d in plan if d>=APART]
    assert len(a)==39 and len(b)==13 and all(d.weekday()==3 for d in plan)
    assert (min(b)-max(a)).days==7
    past={}
    pin_path=root/"exotic308/metrics.json"
    h=sha256(pin_path.read_bytes()).hexdigest()
    data=json.loads(pin_path.read_text())["days"]
    for day,meta in data.items():
        p=root/"printclock_sources"/f"BTCUSDT-aggTrades-{day}.zip"
        m=meta["coverage"]
        if meta["status"]=="received" and m["exact_all"]==m["hours_compared"]==24 and m["minutes_present"]==1440:
            assert sha256(p.read_bytes()).hexdigest()==meta["zip_sha256"]
            past[date.fromisoformat(day)]=meta["zip_bytes"]
    assert past.keys()<=set(plan)
    f=lambda ds:sum(d in past for d in ds)
    required=(720+HOURS_PER_DAY-1)//HOURS_PER_DAY
    result=dict(protocol=PROTOCOL,source_audit_sha256=h,days_in_order=[str(t) for t in plan],
     partitions={name:dict(candidate_days=len(ds),qualified_days=f(ds),max_eligible_hours=len(ds)*HOURS_PER_DAY,
          qualified_hours_upper_bound=f(ds)*HOURS_PER_DAY) for name,ds in (("train",a),("monitor",b))},
     qualified_days=[str(d) for d in sorted(past)],min_train_days_theoretical=required,
     needed_new_valid_days=max(0,required-f(a))+max(0,10-f(b)),
     mean_mib_per_audited_calendar_day=sum(past.values())/len(past)/2**20,
     max_additional_mib=192,reevaluate_downloads_at_mib=48,trained=False,
     implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest())
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,indent=2,sort_keys=True)+"\n")
    print(json.dumps({k:v for k,v in result.items() if k!="days_in_order"},sort_keys=True))

if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--out",type=Path,required=True)
    p.add_argument("--root",type=Path,default=Path("."))
    args=p.parse_args()
    run(args.root,args.out)

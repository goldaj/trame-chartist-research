"""Measure historical coverage of daily SOMA lending summaries and their clock."""
import argparse,json
from collections import Counter
from datetime import datetime,date,time,timedelta,timezone
from hashlib import sha256
from pathlib import Path
from statistics import median
from urllib.request import urlopen
from urllib.parse import urlencode
from zoneinfo import ZoneInfo
NY=ZoneInfo("America/New_York")
UTC=timezone.utc
URL="https://markets.newyorkfed.org/api/seclending/all/results/summary/search.json"

def run(folder,download):
    out={}
    for year in range(2013,2022):
        left,right=f"{year}-01-01",f"{year}-12-31"
        u=URL+"?"+urlencode({"startDate":left,"endDate":right})
        p=folder/f"{year}.json"
        if download and not p.exists():
            folder.mkdir(parents=True,exist_ok=True)
            with urlopen(u,timeout=5) as r:data=r.read(3_000_001)
            assert len(data)<=3_000_000
            p.write_bytes(data)
        raw=p.read_bytes()
        k=json.loads(raw)["seclending"]["operations"]
        result=[a for a in k if a.get("auctionStatus")=="Results" and a.get("operationType")=="Securities Lending"]
        observed=set();days=Counter(); clocks=Counter(); lag=[]; ratios=[]
        gates=Counter();late=0;bad=0;late_day=0
        for r in result:
            day=r["operationDate"];assert left<=day<=right
            assert r["operationId"] not in observed;observed.add(r["operationId"])
            today=date.fromisoformat(day);days[day]+=1
            close=datetime.combine(today,time.fromisoformat(r["closeTime"]),NY)
            upd=datetime.fromisoformat(r["lastUpdated"]).replace(tzinfo=NY)
            clocks[close.astimezone(UTC).strftime("%H:%M")]+=1
            age=(upd-close).total_seconds()/60;lag.append(age)
            late+=age>15;bad+=age<0;late_day+=upd.date()>today
            gate=datetime.combine(max(today,upd.date())+timedelta(days=1),time(0),NY).astimezone(UTC)
            assert gate>=close.astimezone(UTC) and gate>=upd.astimezone(UTC)
            gates[gate.strftime("%H:%M")]+=1
            x,y=r.get("totalParAmtAccepted"),r.get("totalParAmtSubmitted")
            if x is not None and y is not None and 0<=x<=y and y>0:ratios.append(x/y)
        out[year]=dict(source=u,sha256=sha256(raw).hexdigest(),
                       by_type=dict(Counter(a.get("operationType","") for a in k)),same_date_repeat=sum(v-1 for v in days.values()),
                       close_utc=dict(clocks),gate_utc=dict(gates),reported_lag_min_med_max=[min(lag),median(lag),max(lag)] if lag else [],
                       reported_more_15m=int(late),reported_before_close=int(bad),late_day=int(late_day),
                       ratio_coverage=len(ratios),share_full=int(sum(x==1 for x in ratios)),median_ratio=median(ratios) if ratios else None)
    return out
if __name__=="__main__":
    ap=argparse.ArgumentParser();ap.add_argument("folder");ap.add_argument("--download",action="store_true");a=ap.parse_args()
    print(json.dumps(run(Path(a.folder),a.download),sort_keys=True,indent=2))

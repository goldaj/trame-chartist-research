"""Qualify vintage and clock for historical NY Fed SOMA lending result snapshots."""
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
URL="https://markets.newyorkfed.org/api/seclending/all/results/details/search.json"
WINDOWS=(("2013-01-02","2013-01-11"),("2020-03-16","2020-03-27"),
         ("2021-03-08","2021-03-19"),("2021-11-01","2021-11-12"))
def run(folder,download):
    out={}
    for left,right in WINDOWS:
        u=URL+"?"+urlencode({"startDate":left,"endDate":right})
        p=folder/f"{left}--{right}.json"
        if download and not p.exists():
            folder.mkdir(parents=True,exist_ok=True)
            with urlopen(u,timeout=10) as r:data=r.read(8_000_001)
            assert len(data)<=8_000_000
            p.write_bytes(data)
        raw=p.read_bytes()
        k=json.loads(raw)["seclending"]["operations"]
        result=[a for a in k if a.get("auctionStatus")=="Results" and a.get("operationType")=="Securities Lending"]
        observed=set(); clocks=Counter(); updates=Counter(); deltas=[]; detail_lens=[]; discrepancy=0
        features=[];same_day=0
        for r in result:
            day=r["operationDate"];assert left<=day<=right
            assert r["operationId"] not in observed;observed.add(r["operationId"])
            today=date.fromisoformat(day)
            release=datetime.combine(today,time.fromisoformat(r["releaseTime"]),NY)
            close=datetime.combine(today,time.fromisoformat(r["closeTime"]),NY)
            upd=datetime.fromisoformat(r["lastUpdated"]).replace(tzinfo=NY)
            same_day+=int(upd.date()==today)
            clocks[(release.astimezone(UTC).strftime("%H:%M"),close.astimezone(UTC).strftime("%H:%M"))]+=1
            updates[upd.astimezone(UTC).strftime("%H:%M")]+=1
            deltas.append(round((upd-close).total_seconds()/60,3))
            details=r["details"];detail_lens.append(len(details))
            vol=float(r["totalParAmtAccepted"]);sub=float(r["totalParAmtSubmitted"])
            ok=[a for a in details if a.get("weightedAverageRate") is not None and (a.get("parAmtAccepted") or 0)>0]
            accepted=sum(float(a.get("parAmtAccepted") or 0) for a in details)
            discrepancy+=int(accepted!=vol)
            if ok and sub>0:
                v=sum(float(a["parAmtAccepted"]) for a in ok)
                w=sum(float(a["parAmtAccepted"])*float(a["weightedAverageRate"]) for a in ok)/v
                breadth=sum(float(a["weightedAverageRate"])>.05 for a in ok)/len(ok)
                features.append((w,breadth,vol/sub))
            gate=datetime.combine(max(today,upd.date())+timedelta(days=1),time(0),NY)
            assert (gate>=close and gate>=upd)
        out[left]=dict(right=right,source=u,sha256=sha256(raw).hexdigest(),
                       by_type=dict(Counter(a.get("operationType","") for a in k)),same_day_updates=same_day,
                       release_close_utc={a+"/"+b:n for (a,b),n in clocks.items()},update_utc=dict(updates),
                       lag_reported_min_med_max=[min(deltas),median(deltas),max(deltas)] if deltas else [],
                       detail_median=median(detail_lens) if detail_lens else None, accepted_disagrees=discrepancy,
                       compatible_features=len(features),median_summary=[median(a[i] for a in features) for i in range(3)] if features else [])
    return out
if __name__=="__main__":
    ap=argparse.ArgumentParser();ap.add_argument("folder");ap.add_argument("--download",action="store_true");a=ap.parse_args()
    print(json.dumps(run(Path(a.folder),a.download),sort_keys=True,indent=2))

"""Use aggregate provenance only to qualify candidates for a pre-2022 replay."""
import json,sys
from hashlib import sha256
from pathlib import Path
from datetime import datetime,timezone
def run(path):
    raw=Path(path).read_bytes();j=json.loads(raw)
    ts=lambda x:int(datetime.fromisoformat(x).replace(tzinfo=timezone.utc).timestamp()*1000)
    stamp=lambda x:datetime.fromtimestamp(x/1000,timezone.utc).date().isoformat()
    end=ts("2022-01-01");start=ts("2020-09-01");edge=ts("2021-12-01")
    good=[]
    for row in j["sources"]:
        a,b=[row[k] for k in ("timestamp_min_ms","timestamp_max_ms")]
        if a<end and b>=start:
            good.append(dict(name=row["name"],published_start=stamp(a),published_end=stamp(b),
                reaches_dec_2021=a<edge<=b,full_window_bounds=a<=start and b>=end))
    return dict(candidates=good,n_sources=len(j["sources"]),n_overlap=len(good),n_full_bounds=sum(k["full_window_bounds"] for k in good),metadata_sha256=sha256(raw).hexdigest(),
                raw_candidate_tapes_fetched=False,fit=False)
if __name__=="__main__":print(json.dumps(run(sys.argv[1]),sort_keys=True,indent=2))

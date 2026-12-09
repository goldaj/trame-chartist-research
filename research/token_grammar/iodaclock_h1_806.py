"""Aggregate account of an archived IODA outage-source qualification."""
from datetime import datetime,timezone
from hashlib import sha256
from pathlib import Path
import json,sys
PROTOCOL="7d1533af47497ef10047774bddfa4d16ae4775a8"
START=1618704000
END=1618963200
def run(path):
    # Beginning of an event and when it is reported are unequal clocks.
    t=START+3600
    onset=t-900;published=t+900
    assert onset<=t<published
    out={};size=0
    for country in ("CA","US"):
        rr={}
        for key in ("alerts","events","signals","tight"):
            b=(path/(country+"-"+key+".json")).read_bytes();size+=len(b)
            d=json.loads(b);p=d["requestParameters"];rows=d["data"]
            assert d["error"] is None and int(p["from"])==START and int(p["until"])==END
            if key!="signals":assert p["entityCode"]==country and p["entityType"]=="country"
            result=dict(rows=len(rows),sha256=sha256(b).hexdigest(),
              request_time=d["metadata"].get("requestTime"),distinct_record_fields=sorted({k for r in rows for k in r}))
            if key=="signals":
                assert len(rows)==1
                sig=rows[0];assert sig["entityCode"]==country and sig["from"]==START and sig["until"]==END
                step=sig["step"];vals=sig["values"]
                result.update(step=step,returned_bins=len(vals),exclusive_bins=(END-START)//step,
                             all_returned_values_zero=all(x==0 for x in vals))
            else:
                result.update(extend_window_seconds=p.get("extendWindow"),include_alerts=p.get("includeAlerts"))
            rr[key]=result
        out[country]=rr
    assert size<4*1024*1024
    dt=lambda s:datetime.fromtimestamp(s,timezone.utc).isoformat()
    print(json.dumps(dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
         start=dt(START),end_excluded=dt(END),bytes=size,requests=8,results=out,btc_score=None),sort_keys=True,indent=2))
if __name__=="__main__":run(Path(sys.argv[1]))

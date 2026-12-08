"""Audit dated G.17 tables with strict causal release-hour candidates."""
from datetime import datetime,timedelta,timezone
from hashlib import sha256
from pathlib import Path
from zoneinfo import ZoneInfo
import json
PROTOCOL="26e7b086974a3f51d1fb3847671d81da75165aaf"
LABELS=["total","manufacturing","mining","utilities"]
DATA=[["20210115","EST","2020-12",[1.6,0.9,1.6,6.2],[0.5,0.8,2.8,-4.5]],["20210217","EST","2021-01",[0.9,1,2.3,-1.2],[1.3,0.9,0.7,4.9]],["20210316","EDT","2021-02",[-2.2,-3.1,-5.4,7.4],[1.1,1.2,2.1,-0.6]],["20210415","EDT","2021-03",[1.4,2.7,5.7,-11.4],[-2.6,-3.7,-5.6,9.2]],["20210514","EDT","2021-04",[0.7,0.4,0.7,2.6],[2.4,3.1,8.9,-9]],["20210615","EDT","2021-05",[0.8,0.9,1.2,0.2],[0.1,-0.1,-0.4,1.9]],["20210715","EDT","2021-06",[0.4,-0.1,1.4,2.7],[0.7,0.9,0.8,-0.8]],["20210817","EDT","2021-07",[0.9,1.4,1.2,-2.1],[0.2,-0.3,0.5,3.1]]]
def main():
    pairs=[];rows=[]
    for date,zone,m,vals,old in DATA:
        plain=datetime.strptime(date,"%Y%m%d")
        assert (plain.replace(day=1)-timedelta(days=1)).strftime("%Y-%m")==m
        et=plain.replace(hour=9,minute=15,tzinfo=ZoneInfo("America/New_York"));assert et.tzname()==zone
        utc=et.astimezone(timezone.utc)
        gate=(utc+timedelta(hours=1)).replace(minute=0)+timedelta(hours=1)
        if rows:
            p=rows[-1]
            for k,v in zip(LABELS,old):
                a=p["first"][k]
                pairs.append(dict(month=p["month"],key=k,first=a,later=v,opposed=a*v<0,
                  zero_change=(a==0)!=(v==0),later_release=date))
        rows.append(dict(date=date,month=m,pdf=f"https://www.federalreserve.gov/releases/g17/{date}/g17.pdf#page=1",
          html=f"https://www.federalreserve.gov/releases/g17/{date}/table0.htm",utc=utc.isoformat(),gate=gate.isoformat(),
          first=dict(zip(LABELS,vals)),opposed=[k for k,v in zip(LABELS[1:],vals[1:]) if vals[0]*v<0]))
    out=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      transcription_sha256=sha256(json.dumps(DATA,separators=(",",":")).encode()).hexdigest(),
      rows=rows,pairs=pairs,opposed_editions=sum(bool(r["opposed"]) for r in rows),
      revision_oppositions=sum(bool(p["opposed"]) for p in pairs),revision_zero_changes=sum(bool(p["zero_change"]) for p in pairs))
    print(json.dumps(out,indent=2,sort_keys=True))
if __name__=="__main__":
    main()

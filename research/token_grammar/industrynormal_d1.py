"""Audit twelve ordinary 2019 G.17 releases, no model."""
from datetime import datetime,timedelta,timezone
from hashlib import sha256
from pathlib import Path
from statistics import median
from zoneinfo import ZoneInfo
import json
PROTOCOL="bf0ea6089479141d1cfd018e0ee930e279efee3f"
LABELS=["total","manufacturing","mining","utilities"]
DATA=[["20190118","EST","2018-12",[0.3,1.1,1.5,-6.3],[0.4,0.1,1.1,1.3]],["20190215","EST","2019-01",[-0.6,-0.9,0.1,0.4],[0.1,0.8,1.5,-6.9]],["20190315","EDT","2019-02",[0.1,-0.4,0.3,3.7],[-0.4,-0.5,0.3,-0.9]],["20190416","EDT","2019-03",[-0.1,0,-0.8,0.2],[0.1,-0.3,0,3.7]],["20190515","EDT","2019-04",[-0.5,-0.5,1.6,-3.5],[0.2,0,-0.4,2.2]],["20190614","EDT","2019-05",[0.4,0.2,0.1,2.1],[-0.4,-0.5,2.2,-3.1]],["20190716","EDT","2019-06",[0,0.4,0.2,-3.6],[0.4,0.2,0.2,2.4]],["20190815","EDT","2019-07",[-0.2,-0.4,-1.8,3.1],[0.2,0.6,0.6,-3.3]],["20190917","EDT","2019-08",[0.6,0.5,1.4,0.6],[-0.1,-0.4,-1.5,3.7]],["20191017","EDT","2019-09",[-0.4,-0.5,-1.3,1.4],[0.8,0.6,2.4,0.2]],["20191115","EST","2019-10",[-0.8,-0.6,-0.7,-2.6],[-0.3,-0.5,-0.8,1.9]],["20191217","EST","2019-11",[1.1,1.1,-0.2,2.9],[-0.9,-0.7,-0.8,-2.4]]]
def main():
    pairs=[];rows=[]
    for date,zone,m,vals,old in DATA:
        plain=datetime.strptime(date,"%Y%m%d")
        assert (plain.replace(day=1)-timedelta(days=1)).strftime("%Y-%m")==m
        et=plain.replace(hour=9,minute=15,tzinfo=ZoneInfo("America/New_York"));assert et.tzname()==zone
        utc=et.astimezone(timezone.utc)
        gate=(utc+timedelta(days=1)).replace(hour=0,minute=0)
        if rows:
            p=rows[-1]
            for k,v in zip(LABELS,old):
                a=p["first"][k]
                pairs.append(dict(month=p["month"],key=k,first=a,later=v,opposed=a*v<0,
                  zero_change=(a==0)!=(v==0),later_release=date))
        z=vals[1:];gap=max(z)-min(z)
        base=f"https://www.federalreserve.gov/releases/g17/{date}"
        rows.append(dict(date=date,month=m,pdf=base+"/g17.pdf#page=1",table=base+"/table0.htm",
          utc=utc.isoformat(),gate=gate.isoformat(),
          first=dict(zip(LABELS,vals)),sector_spread_pp=gap,sector_relative_spread=gap/max(map(abs,z)),
          opposed=[k for k,v in zip(LABELS[1:],z) if vals[0]*v<0]))
    def aggregate(a):
        return dict(n=len(a),opposed=sum(bool(x["opposed"]) for x in a),pp=median(x["sector_spread_pp"] for x in a),
                    relative=median(x["sector_relative_spread"] for x in a))
    out=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      transcription_sha256=sha256(json.dumps(DATA,separators=(",",":")).encode()).hexdigest(),
      rows=rows,pairs=pairs,ordinary_2019=aggregate(rows),
      revision_oppositions=sum(bool(p["opposed"]) for p in pairs),revision_zero_changes=sum(bool(p["zero_change"]) for p in pairs))
    print(json.dumps(out,indent=2,sort_keys=True))
if __name__=="__main__":
    main()


"""Audit twelve ordinary 2018 G.17 releases, no model."""
from datetime import datetime,timedelta,timezone
from hashlib import sha256
from pathlib import Path
from statistics import median
from zoneinfo import ZoneInfo
import json
PROTOCOL="0c443f70bfe0b50e245d2d6a46f8070ac5376c14"
LABELS=["total","manufacturing","mining","utilities"]
DATA=[["20180117","EST","2017-12",[0.9,0.1,1.6,5.6],[-0.1,0.3,0.1,-3.1]],["20180215","EST","2018-01",[-0.1,0,-1,0.6],[0.4,0,-0.4,4.6]],["20180316","EDT","2018-02",[1.1,1.2,4.3,-4.7],[-0.3,-0.2,-1.5,1.3]],["20180417","EDT","2018-03",[0.5,0.1,1,3],[1,1.5,2.9,-5]],["20180516","EDT","2018-04",[0.7,0.5,1.1,1.9],[0.7,0,0.8,6.1]],["20180615","EDT","2018-05",[-0.1,-0.7,1.8,1.1],[0.9,0.6,1,3.2]],["20180717","EDT","2018-06",[0.6,0.8,1.2,-1.5],[-0.5,-1,2.2,-0.7]],["20180815","EDT","2018-07",[0.1,0.3,-0.3,-0.5],[1,0.8,2.9,-0.7]],["20180914","EDT","2018-08",[0.4,0.2,0.7,1.2],[0.4,0.3,0.7,0.1]],["20181016","EDT","2018-09",[0.3,0.2,0.5,0],[0.4,0.3,0.4,1.1]],["20181116","EST","2018-10",[0.1,0.3,-0.3,-0.5],[0.2,0.3,-0.1,-0.1]],["20181214","EST","2018-11",[0.6,0,1.7,3.3],[-0.2,-0.1,-0.7,0.2]]]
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
                  zero_change=(a==0)!=(v==0),later_release=date,crosses_annual_revision=date=="20180417"))
        z=vals[1:];gap=max(z)-min(z)
        base=f"https://www.federalreserve.gov/releases/g17/{date}"
        rows.append(dict(date=date,month=m,pdf=base+"/g17.pdf#page=1",table=base+"/g17.pdf#page=1",
          utc=utc.isoformat(),gate=gate.isoformat(),
          first=dict(zip(LABELS,vals)),sector_spread_pp=gap,sector_relative_spread=gap/max(map(abs,z)),
          opposed=[k for k,v in zip(LABELS[1:],z) if vals[0]*v<0]))
    def aggregate(a):
        return dict(n=len(a),opposed=sum(bool(x["opposed"]) for x in a),pp=median(x["sector_spread_pp"] for x in a),
                    relative=median(x["sector_relative_spread"] for x in a))
    out=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      transcription_sha256=sha256(json.dumps(DATA,separators=(",",":")).encode()).hexdigest(),
      rows=rows,pairs=pairs,ordinary_2018=aggregate(rows),annual_revision_date="2018-03-23",
      revision_oppositions=sum(bool(p["opposed"]) for p in pairs),revision_zero_changes=sum(bool(p["zero_change"]) for p in pairs))
    print(json.dumps(out,indent=2,sort_keys=True))
if __name__=="__main__":
    main()



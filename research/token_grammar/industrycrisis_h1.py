"""Audit twelve ordinary 2020 G.17 releases, no model."""
from datetime import datetime,timedelta,timezone
from hashlib import sha256
from pathlib import Path
from statistics import median
from zoneinfo import ZoneInfo
import json
PROTOCOL="9f300c1dd12dbefb97ec3fc04d75f12b47c13fa4"
LABELS=["total","manufacturing","mining","utilities"]
DATA=[["20200117","EST","2019-12",[-0.3,0.2,1.3,-5.6],[0.8,1,-0.2,1]],["20200214","EST","2020-01",[-0.3,-0.1,1.2,-4],[-0.4,0.1,1.5,-6.2]],["20200317","EDT","2020-02",[0.6,0.1,-1.5,7.1],[-0.5,-0.2,1,-4.9]],["20200415","EDT","2020-03",[-5.4,-6.3,-2,-3.9],[0.5,-0.1,-1.3,7]],["20200515","EDT","2020-04",[-11.2,-13.7,-6.1,-0.9],[-4.5,-5.5,-1.1,-1.9]],["20200616","EDT","2020-05",[1.4,3.8,-6.8,-2.3],[-12.5,-15.5,-6.1,0.1]],["20200715","EDT","2020-06",[5.4,7.2,-2.9,4.2],[1.4,3.8,-6.1,-3.5]],["20200814","EDT","2020-07",[3,3.4,0.8,3.3],[5.7,7.4,-0.3,2]],["20200915","EDT","2020-08",[0.4,1,-2.5,-0.4],[3.5,3.9,1.4,3.8]],["20201016","EDT","2020-09",[-0.6,-0.3,1.7,-5.6],[0.4,1.2,-2.4,-1]],["20201117","EST","2020-10",[1.1,1,-0.6,3.9],[-0.4,0.1,1.2,-5.2]],["20201215","EST","2020-11",[0.4,0.8,2.3,-4.3],[0.9,1.1,-0.7,1.8]]]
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
        z=vals[1:];gap=max(z)-min(z)
        base=f"https://www.federalreserve.gov/releases/g17/{date}"
        rows.append(dict(date=date,month=m,pdf=base+"/g17.pdf#page=1",table=base+("/g17.pdf#page=1" if date=="20200814" else "/table0.htm"),
          utc=utc.isoformat(),gate=gate.isoformat(),
          first=dict(zip(LABELS,vals)),sector_spread_pp=gap,sector_relative_spread=gap/max(map(abs,z)),
          opposed=[k for k,v in zip(LABELS[1:],z) if vals[0]*v<0]))
    def aggregate(a):
        return dict(n=len(a),opposed=sum(bool(x["opposed"]) for x in a),pp=median(x["sector_spread_pp"] for x in a),
                    relative=median(x["sector_relative_spread"] for x in a))
    stress={"20200415","20200515","20200616"}
    out=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      transcription_sha256=sha256(json.dumps(DATA,separators=(",",":")).encode()).hexdigest(),
      rows=rows,pairs=pairs,crisis=aggregate([x for x in rows if x["date"] in stress]),
      other=aggregate([x for x in rows if x["date"] not in stress]),
      revision_oppositions=sum(bool(p["opposed"]) for p in pairs),revision_zero_changes=sum(bool(p["zero_change"]) for p in pairs))
    print(json.dumps(out,indent=2,sort_keys=True))
if __name__=="__main__":
    main()

"""Audit twelve ordinary 2017 G.17 releases, no model."""
from datetime import datetime,timedelta,timezone
from hashlib import sha256
from pathlib import Path
from statistics import median
from zoneinfo import ZoneInfo
import json
PROTOCOL="5e263abf1b0fa5648b7d289f5fbd2e1093d4c3d3"
LABELS=["total","manufacturing","mining","utilities"]
DATA=[["20170118","EST","2016-12",[0.8,0.2,0,6.6],[-0.7,-0.1,-0.7,-4.6]],["20170215","EST","2017-01",[-0.3,0.2,2.8,-5.7],[0.6,0.2,-1.4,5.1]],["20170317","EDT","2017-02",[0,0.5,2.7,-5.7],[-0.1,0.5,2.2,-5.8]],["20170418","EDT","2017-03",[0.5,-0.4,0.1,8.6],[0.1,0.3,2.9,-5.8]],["20170516","EDT","2017-04",[1,1,1.2,0.7],[0.4,-0.4,-0.4,8.2]],["20170615","EDT","2017-05",[0,-0.4,1.6,0.4],[1.1,1.1,1.5,0.7]],["20170714","EDT","2017-06",[0.4,0.2,1.6,0],[0.1,-0.4,1.9,0.8]],["20170817","EDT","2017-07",[0.2,-0.1,0.5,1.6],[0.4,0.2,2,-1.2]],["20170915","EDT","2017-08",[-0.9,-0.3,-0.8,-5.5],[0.4,0,1.3,1.5]],["20171017","EDT","2017-09",[0.3,0.1,0.4,1.5],[-0.7,-0.2,-0.2,-4.9]],["20171116","EST","2017-10",[0.9,1.3,-1.3,2],[0.4,0.4,1.5,-1]],["20171215","EST","2017-11",[0.2,0.2,2,-1.9],[1.2,1.4,-0.6,2]]]
def reconcile():
    from research.token_grammar import industrybase_h1 as a,industrynormal_d1 as b,industrycrisis_h1 as c,industryclock_h1 as d,industrialmix_d1 as e
    calendar=sorted(datetime.strptime(x,"%d-%B-%Y").strftime("%Y%m%d") for x in e.CAL.split())
    observed=sorted(row[0] for source in (DATA,a.DATA,b.DATA,c.DATA,d.DATA,e.DATA) for row in source)
    assert len(set(observed))==60 and observed==calendar
    return dict(observed=len(observed),expected=len(calendar),exact=True)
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
                  zero_change=(a==0)!=(v==0),later_release=date,crosses_annual_revision=date=="20170418"))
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
      rows=rows,pairs=pairs,ordinary_2017=aggregate(rows),annual_revision_date="2017-03-31",calendar_match=reconcile(),
      revision_oppositions=sum(bool(p["opposed"]) for p in pairs),revision_zero_changes=sum(bool(p["zero_change"]) for p in pairs))
    print(json.dumps(out,indent=2,sort_keys=True))
if __name__=="__main__":
    main()




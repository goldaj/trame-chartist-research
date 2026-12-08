"""Audit four dated G.17 summary tables and publication calendar, no BTC fit."""
from collections import Counter
from datetime import datetime,timezone,timedelta
from hashlib import sha256
from pathlib import Path
from zoneinfo import ZoneInfo
import json
PROTOCOL="afb94bc93d80e64029e74795fffe09bc48cfdeb2"
CAL="14-September-2018 16-October-2018 16-November-2018 14-December-2018 18-January-2019 15-February-2019 15-March-2019 16-April-2019 15-May-2019 14-June-2019 16-July-2019 15-August-2019 17-September-2019 17-October-2019 15-November-2019 17-December-2019 17-January-2020 14-February-2020 17-March-2020 15-April-2020 15-May-2020 16-June-2020 15-July-2020 14-August-2020 15-September-2020 16-October-2020 17-November-2020 15-December-2020 15-January-2021 17-February-2021 16-March-2021 15-April-2021 14-May-2021 15-June-2021 15-July-2021 17-August-2021 15-September-2021 18-October-2021 16-November-2021 16-December-2021 14-July-2017 17-August-2017 15-September-2017 17-October-2017 16-November-2017 15-December-2017 17-January-2018 15-February-2018 16-March-2018 17-April-2018 16-May-2018 15-June-2018 17-July-2018 15-August-2018 18-January-2017 15-February-2017 17-March-2017 18-April-2017 16-May-2017 15-June-2017"
# Published date, printed timezone, month of first print, aggregate/manuf/mining/utilities;
# previous month as printed in the same edition. Federal Reserve summary tables.
DATA=[
 ("20210915","EDT","2021-08",(.4,.2,-.6,3.3),(.8,1.6,1.,-4.)),
 ("20211018","EDT","2021-09",(-1.3,-.7,-2.3,-3.6),(-.1,-.4,-.9,2.6)),
 ("20211116","EST","2021-10",(1.6,1.2,4.1,1.2),(-1.3,-.7,-2.3,-3.7)),
 ("20211216","EST","2021-11",(.5,.7,.7,-.8),(1.7,1.4,4.3,.6)),
]
LABELS=["total","manufacturing","mining","utilities"]
def sign(a):return (a>0)-(a<0)
def main():
    cal=sorted(datetime.strptime(s,"%d-%B-%Y").date() for s in CAL.split())
    counts=Counter(x.year for x in cal)
    assert len(set((x.month,x.year) for x in cal))==60 and set(counts.values())=={12}
    vintages=[];releases=[]
    for date,zone,reference,first,previous in DATA:
        plain=datetime.strptime(date,"%Y%m%d")
        assert plain.date() in cal
        et=plain.replace(hour=9,minute=15,tzinfo=ZoneInfo("America/New_York"));assert et.tzname()==zone
        utc=et.astimezone(timezone.utc);gate=(utc+timedelta(days=1)).replace(hour=0,minute=0)
        releases.append(dict(date=date,reference=reference,utc=utc.isoformat(),d1_gate=gate.isoformat(),
           url=f"https://www.federalreserve.gov/releases/g17/{date}/g17.pdf#page=1",numbers=dict(zip(LABELS,first)),
           opposed=[k for k,v in zip(LABELS[1:],first[1:]) if sign(v)*sign(first[0])<0]))
        if len(releases)>1:
            earlier=releases[-2]
            for k,v in zip(LABELS,previous):
                a=earlier["numbers"][k]
                vintages.append(dict(reference=earlier["reference"],first=a,following=v,key=k,changed=sign(a)!=sign(v)))
    serial=json.dumps([CAL,DATA],separators=(",",":")).encode()
    return dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      transcription_sha256=sha256(serial).hexdigest(),calendar_rows_by_year=counts,
      release_rows=releases,revision_pairs=vintages,sign_changes=sum(x["changed"] for x in vintages))
if __name__=="__main__":
    print(json.dumps(main(),indent=2,sort_keys=True))

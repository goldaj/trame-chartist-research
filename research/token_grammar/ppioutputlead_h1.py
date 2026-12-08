"""Audit producer-price/production vintages and the lead between their releases."""
from hashlib import sha256
import json
from datetime import datetime,timezone,timedelta
from pathlib import Path
from zoneinfo import ZoneInfo
from research.token_grammar.industrialmix_d1 import DATA as OUTPUT
PROTOCOL="daf239ba9959e88cd9f84da5496feba9f9df2a7b"
# Release, month, final demand total/goods/services/ex food energy and trade services,
# headline estimates for prior months printed in the same issue (tranche only).
DATA=[
 ("20210910","2021-08",(.7,1.,.7,.3),{}),
 ("20211014","2021-09",(.5,1.3,.2,.1),{"2021-08":.7}),
 ("20211109","2021-10",(.6,1.2,.2,.4),{"2021-08":.7,"2021-09":.5}),
 ("20211214","2021-11",(.8,1.2,.7,.7),{"2021-08":.6,"2021-09":.6,"2021-10":.6}),
]
def clock(date,hour,minute):
    d=datetime.strptime(date,"%Y%m%d")
    t=d.replace(hour=hour,minute=minute,tzinfo=ZoneInfo("America/New_York")).astimezone(timezone.utc)
    gate=(t+timedelta(hours=1)).replace(minute=0)+timedelta(hours=1)
    return t,gate
def main():
    out={m:(d,v) for d,z,m,v,_ in OUTPUT};assert len(out)==4
    first={};record=[];revisions=[]
    for date,month,v,previous in DATA:
        other,shape=out[month]
        px,pg=clock(date,8,30);g17,gg=clock(other,9,15)
        assert px<pg<g17<gg and all(m in first for m in previous)
        for k,r in previous.items():
            revisions.append(dict(month=k,first=first[k],later=r,reprinted=date,changed=r!=first[k]))
        first[month]=v[0]
        record.append(dict(month=month,ppi_url="https://www.bls.gov/news.release/archives/ppi_"+px.strftime("%m%d%Y")+".htm",
          g17_url=f"https://www.federalreserve.gov/releases/g17/{other}/g17.pdf#page=1",ppi_utc=px.isoformat(),
          g17_utc=g17.isoformat(),ppi_candidate=pg.isoformat(),g17_candidate=gg.isoformat(),
          embargo_separation_h=(g17-px).total_seconds()/3600,candidate_separation_h=(gg-pg).total_seconds()/3600,
          ppi=dict(zip(("total","goods","services","core_ex_food_energy_trade"),v)),g17_first_total=shape[0],
          opposite=v[0]*shape[0]<0))
    serial=json.dumps([DATA,OUTPUT],separators=(",",":")).encode()
    return dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      transcription_sha256=sha256(serial).hexdigest(),paired_releases=record,revisions=revisions,
      revisions_changed=sum(x["changed"] for x in revisions),fit=False)
if __name__=="__main__":
    print(json.dumps(main(),indent=2,sort_keys=True))

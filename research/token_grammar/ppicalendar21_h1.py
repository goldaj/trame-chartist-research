"""Complete 2021 PPI source editions and compare matched G.17 candidate clocks."""
from hashlib import sha256
import json
from pathlib import Path
from research.token_grammar.ppioutputlead_h1 import DATA as LATE,clock
from research.token_grammar.industryclock_h1 import DATA as G17
PROTOCOL="337c080ca9f5516f9acc217ab54dc0549cbbf86c"
DATA=[
 ("20210115","2020-12",(.3,1.1,-.1,.4)),
 ("20210217","2021-01",(1.3,1.4,1.3,1.2)),
 ("20210312","2021-02",(.5,1.4,.1,.2)),
 ("20210409","2021-03",(1.,1.7,.7,.6)),
 ("20210513","2021-04",(.6,.6,.6,.7)),
 ("20210615","2021-05",(.8,1.5,.6,.7)),
 ("20210714","2021-06",(1.,1.2,.8,.5)),
 ("20210812","2021-07",(1.,.6,1.1,.9)),
]
CALENDAR="20210115 20210217 20210312 20210409 20210513 20210615 20210714 20210812 20210910 20211014 20211109 20211214".split()
def main():
    lookup={m:(d,v) for d,z,m,v,_ in G17}
    assert [a[0] for a in DATA+LATE]==CALENDAR
    record=[]
    for date,month,v in DATA:
        other,shape=lookup[month]
        px,pg=clock(date,8,30);g17,gg=clock(other,9,15)
        record.append(dict(month=month,ppi_url="https://www.bls.gov/news.release/archives/ppi_"+px.strftime("%m%d%Y")+".htm",
          g17_url=f"https://www.federalreserve.gov/releases/g17/{other}/g17.pdf#page=1",ppi_utc=px.isoformat(),
          g17_utc=g17.isoformat(),ppi_candidate=pg.isoformat(),g17_candidate=gg.isoformat(),
          embargo_separation_h=(g17-px).total_seconds()/3600,candidate_separation_h=(gg-pg).total_seconds()/3600,
          ppi=dict(zip(("total","goods","services","core_ex_food_energy_trade"),v)),g17_first_total=shape[0],
          same_date=px.date()==g17.date(),opposite=v[0]*shape[0]<0))
    serial=json.dumps([DATA,LATE,G17],separators=(",",":")).encode()
    return dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      transcription_sha256=sha256(serial).hexdigest(),paired_releases=record,total_2021=len(CALENDAR),
      same_date=sum(x["same_date"] for x in record),ppi_first=sum(x["candidate_separation_h"]>0 for x in record),fit=False)
if __name__=="__main__":
    print(json.dumps(main(),indent=2,sort_keys=True))

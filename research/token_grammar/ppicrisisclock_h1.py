"""H1-619: original BLS producer prices and official 2020 Fed G.17 timing."""
from datetime import timedelta
from hashlib import sha256
from pathlib import Path
import json
from industrycrisis_h1 import DATA as G17
import claimindustrygap_h1 as clock
PROTOCOL="8156ee09686b23fdb3315a6a4721f6aadd76f1e2"
PPI=[
 ("01152020","EST","2019-12",[.1,.3,0,.1]),
 ("02192020","EST","2020-01",[.5,.1,.7,.4]),
 ("03122020","EDT","2020-02",[-.6,-.9,-.3,-.1]),
 ("04092020","EDT","2020-03",[-.2,-1.,.2,-.2]),
 ("05132020","EDT","2020-04",[-1.3,-3.3,-.2,-.9]),
 ("06112020","EDT","2020-05",[.4,1.6,-.2,.1])]
def main():
    rows=[]
    for (sd,zone,month,x),(gd,gzone,gmonth,g,_) in zip(PPI,G17[:6]):
        d=clock.date(sd[4:]+sd[:4]);k=clock.date(gd)
        a,b=clock.utc(d,8,30),clock.utc(k,9,15)
        assert a.astimezone(clock.ET).tzname()==zone and b.astimezone(clock.ET).tzname()==gzone
        assert month==gmonth==(d.replace(day=1)-timedelta(days=1)).strftime("%Y-%m")
        u,v=clock.h1(a),clock.h1(b)
        rows.append(dict(month=month,ppi_url=f"https://www.bls.gov/news.release/archives/ppi_{sd}.htm",
            g17_url=f"https://www.federalreserve.gov/releases/g17/{gd}/g17.pdf#page=1",
            ppi_utc=a.isoformat(),g17_utc=b.isoformat(),ppi_h1=u.isoformat(),g17_h1=v.isoformat(),
            g17_minus_ppi_h1_hours=int((v-u)/clock.H),same_utc_day=a.date()==b.date(),
            ppi=dict(zip(["total","goods","services","ex_food_energy_trade"],x)),g17_total=g[0],
            same_sign=g[0]*x[0]>0,opposed=g[0]*x[0]<0))
    print(json.dumps(dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      rows=rows,n=len(rows),same_utc_day=sum(x["same_utc_day"] for x in rows),
      same_sign=sum(x["same_sign"] for x in rows),opposite_sign=sum(x["opposed"] for x in rows),
      ppi_earlier=sum(x["g17_minus_ppi_h1_hours"]>0 for x in rows),no_fit=True,reserve_opened=False),indent=2,sort_keys=True))
if __name__=="__main__":main()

"""D1-544: audit first print US import/export price indexes before linking them."""
from datetime import timedelta
from hashlib import sha256
from pathlib import Path
import json
from research.token_grammar.ppicalendar21_h1 import DATA as PPI
from research.token_grammar import ppiwaitmask_d1 as cal
PROTOCOL="3942ca05ee480df0619548c0d03539cbaeec59d0"
MXP=[
 ("01142021","2020-12",[.9,.4,1.1,1.3],None),
 ("02182021","2021-01",[1.4,.8,2.5,2.2],[1.0,1.3]),
 ("03162021","2021-02",[1.3,.4,1.6,1.5],[1.4,2.5]),
 ("04142021","2021-03",[1.2,.8,2.1,2.0],[1.3,1.6])]
def url(s):return f"https://www.bls.gov/news.release/archives/ximpim_{s}.htm"
def main():
    c=cal.cal.c.clock
    d1=lambda t:c.d1(t+timedelta(hours=1))
    out=[];rev=[]
    for i,((sd,m,x,last),(pd,pm,p)) in enumerate(zip(MXP,PPI[:4],strict=True)):
        assert m==pm
        d=c.date(sd[4:]+sd[:4]);assert (d.replace(day=1)-timedelta(days=1)).strftime("%Y-%m")==m
        t=c.utc(d,8,30);pt=c.utc(c.date(pd),8,30)
        out.append(dict(month=m,mxp_url=url(sd),ppi_url=f"https://www.bls.gov/news.release/archives/ppi_{pd[4:]}{pd[:4]}.htm",
            mxp_utc=t.isoformat(),ppi_utc=pt.isoformat(),h1_gate=c.h1(t).isoformat(),d1_gate=d1(t).isoformat(),
            mxp_minus_ppi_h1_hours=(c.h1(t)-c.h1(pt))//c.H,mxp_minus_ppi_d1_days=(d1(t)-d1(pt))//c.DAY,
            mxp=dict(zip(("import","import_ex_fuel","export","export_ex_farm"),x)),
            same_sign_as_ppi=[k for k,v in zip(("import","export"),(x[0],x[2])) if p[0]*v>0],
            ppi_final_demand_sa_pct=p[0],mxp_seasonally_adjusted=False))
        if i:
            prev=MXP[i-1]
            for k,old,new in zip(("import","export"),(prev[2][0],prev[2][2]),last):
                if old!=new:rev.append(dict(month=prev[1],series=k,initial=old,later=new,available_at=t.isoformat(),url=url(sd)))
    rev.append(dict(month="2021-01",series="export",initial=2.5,later=2.6,available_at=out[-1]["mxp_utc"],url=out[-1]["mxp_url"]))
    print(json.dumps(dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      rows=out,revisions=rev,market_data_read=False,no_fit=True,reserve_opened=False),indent=2,sort_keys=True))
if __name__=="__main__":main()

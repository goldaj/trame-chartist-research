"""H1-630: US import/export first prints May through August 2021."""
from datetime import timedelta
from hashlib import sha256
from pathlib import Path
import json
from research.token_grammar.ppicalendar21_h1 import DATA as PPI
from research.token_grammar import ppiwaitmask_d1 as cal
PROTOCOL="ff9ffab06b6c4fef9ea7f8894a37c9586740bd40"
from research.token_grammar.borderprice_d1 import MXP as EARLY
MXP=[
 ("05142021","2021-04",[.7,.7,.8,.9],[1.4,2.4]),
 ("06162021","2021-05",[1.1,.9,2.2,1.7],[.8,1.1]),
 ("07152021","2021-06",[1.0,.7,1.2,1.1],[1.4,2.2]),
 ("08132021","2021-07",[.3,0,1.3,1.6],[1.1,1.2])]
def url(s):return f"https://www.bls.gov/news.release/archives/ximpim_{s}.htm"
def main():
    c=cal.cal.c.clock
    d1=lambda t:c.d1(t+timedelta(hours=1))
    out=[];rev=[]
    for i,((sd,m,x,last),(pd,pm,p)) in enumerate(zip(MXP,PPI[4:8],strict=True)):
        assert m==pm
        d=c.date(sd[4:]+sd[:4]);assert (d.replace(day=1)-timedelta(days=1)).strftime("%Y-%m")==m
        t=c.utc(d,8,30);pt=c.utc(c.date(pd),8,30)
        out.append(dict(month=m,mxp_url=url(sd),ppi_url=f"https://www.bls.gov/news.release/archives/ppi_{pd[4:]}{pd[:4]}.htm",
            mxp_utc=t.isoformat(),ppi_utc=pt.isoformat(),h1_gate=c.h1(t).isoformat(),d1_gate=d1(t).isoformat(),
            mxp_minus_ppi_h1_hours=(c.h1(t)-c.h1(pt))//c.H,mxp_minus_ppi_d1_days=(d1(t)-d1(pt))//c.DAY,
            mxp=dict(zip(("import","import_ex_fuel","export","export_ex_farm"),x)),
            import_minus_ex_fuel_pp=round(x[0]-x[1],3),export_minus_ex_farm_pp=round(x[2]-x[3],3),
            same_sign_as_ppi=[k for k,v in zip(("import","export"),(x[0],x[2])) if p[0]*v>0],
            ppi_final_demand_sa_pct=p[0],mxp_seasonally_adjusted=False))
        if last:
            prev=MXP[i-1] if i else EARLY[-1]
            for k,old,new in zip(("import","export"),(prev[2][0],prev[2][2]),last):
                if old!=new:rev.append(dict(month=prev[1],series=k,initial=old,later=new,available_at=t.isoformat(),url=url(sd)))

    print(json.dumps(dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      rows=out,revisions=rev,market_data_read=False,no_fit=True,reserve_opened=False),indent=2,sort_keys=True))
if __name__=="__main__":main()

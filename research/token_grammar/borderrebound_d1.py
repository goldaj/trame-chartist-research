"""D1-549: complete MXP 2020 and compare total to PPI."""
from datetime import timedelta
from hashlib import sha256
from pathlib import Path
import json
from research.token_grammar.ppicrisisclock_h1 import PPI as EARLY_PPI
from research.token_grammar.ppicrisislate_d1 import LATE as LATE_PPI
from research.token_grammar.bordercrisis_h1 import MXP as EARLY_MXP
from research.token_grammar import ppiwaitmask_d1 as cal
PROTOCOL="52e343b7d60cc3cb63c6cdf3a3bd4d94f76cf36b"
LATE=[
 ("07152020","2020-06",[1.4,.3,1.4,1.4],[.8,.4]),
 ("08132020","2020-07",[.7,.2,.8,.7],[1.4,1.2]),
 ("09152020","2020-08",[.9,.7,.5,.8],[1.2,.9]),
 ("10152020","2020-09",[.3,.6,.6,.3],[1.0,.5]),
 ("11172020","2020-10",[-.1,.1,.2,0],[.2,.6]),
 ("12152020","2020-11",[.1,-.3,.6,.3],[-.1,.2])]
MXP=EARLY_MXP+LATE
PPI=EARLY_PPI+LATE_PPI
def url(s):return f"https://www.bls.gov/news.release/archives/ximpim_{s}.htm"
def main():
    c=cal.cal.c.clock
    d1=lambda t:c.d1(t+timedelta(hours=1))
    out=[];rev=[]
    for i,((sd,m,x,last),(pd,zone,pm,p)) in enumerate(zip(MXP,PPI,strict=True)):
        assert m==pm
        d=c.date(sd[4:]+sd[:4]);assert (d.replace(day=1)-timedelta(days=1)).strftime("%Y-%m")==m
        t=c.utc(d,8,30);pt=c.utc(c.date(pd[4:]+pd[:4]),8,30)
        out.append(dict(month=m,mxp_url=url(sd),ppi_url=f"https://www.bls.gov/news.release/archives/ppi_{pd}.htm",
            mxp_utc=t.isoformat(),ppi_utc=pt.isoformat(),h1_gate=c.h1(t).isoformat(),d1_gate=d1(t).isoformat(),
            mxp_minus_ppi_h1_hours=(c.h1(t)-c.h1(pt))//c.H,mxp_minus_ppi_d1_days=(d1(t)-d1(pt))//c.DAY,
            mxp=dict(zip(("import","import_ex_fuel","export","export_ex_farm"),x)),
            same_sign_as_ppi=[k for k,v in zip(("import","export"),(x[0],x[2])) if p[0]*v>0],
            ppi_final_demand_sa_pct=p[0],mxp_seasonally_adjusted=False))
        if i>=6:
            prev=MXP[i-1]
            for k,old,new in zip(("import","export"),(prev[2][0],prev[2][2]),last):
                if old!=new:rev.append(dict(month=prev[1],series=k,initial=old,later=new,available_at=t.isoformat(),url=url(sd)))

    print(json.dumps(dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      rows=out,revisions_in_new_releases=rev,
      import_opposed=sum(r['mxp']['import']*r['ppi_final_demand_sa_pct']<0 for r in out),
      export_opposed=sum(r['mxp']['export']*r['ppi_final_demand_sa_pct']<0 for r in out),
      mxp_before=sum(r['mxp_minus_ppi_h1_hours']<0 for r in out),same_d1=sum(r['mxp_minus_ppi_d1_days']==0 for r in out),market_data_read=False,no_fit=True,reserve_opened=False),indent=2,sort_keys=True))
if __name__=="__main__":main()

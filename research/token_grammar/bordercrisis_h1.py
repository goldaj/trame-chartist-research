"""H1-634: original import/export price prints before and during pandemic onset."""
from datetime import timedelta
from hashlib import sha256
from pathlib import Path
import json
from research.token_grammar.ppicrisisclock_h1 import PPI
from research.token_grammar import ppiwaitmask_d1 as cal
PROTOCOL="bf8d6845571f5feba2afc5e061579f26990cf2da"
MXP=[
 ("01162020","2019-12",[.3,0,-.2,-.1],None),
 ("02142020","2020-01",[0,.2,.7,.7],[.2,-.2]),
 ("03132020","2020-02",[-.5,.3,-1.1,-1.0],[.1,.6]),
 ("04142020","2020-03",[-2.3,0,-1.6,-1.5],[-.7,-1.1]),
 ("05142020","2020-04",[-2.6,-.5,-3.3,-3.3],[-2.4,-1.7]),
 ("06122020","2020-05",[1.,.1,.5,.6],[-2.6,-3.3])]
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
        if i:
            prev=MXP[i-1]
            for k,old,new in zip(("import","export"),(prev[2][0],prev[2][2]),last):
                if old!=new:rev.append(dict(month=prev[1],series=k,initial=old,later=new,available_at=t.isoformat(),url=url(sd)))

    print(json.dumps(dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      rows=out,revisions=rev,market_data_read=False,no_fit=True,reserve_opened=False),indent=2,sort_keys=True))
if __name__=="__main__":main()

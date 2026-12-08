"""D1-551: first half of 2019 border-price release calendar."""
from datetime import timedelta
from hashlib import sha256
from pathlib import Path
import json
from research.token_grammar.ppiprecrisis_h1 import PPI
from research.token_grammar.industrynormal_d1 import DATA as G17
from research.token_grammar import ppiwaitmask_d1 as cal
PROTOCOL="87bf1bf524996c919da628677d2e0261e42418c2"
MXP=[
 ("01162019","2018-12",[-1.,0,-.6,-1.1],None),
 ("02152019","2019-01",[-.5,-.2,-.6,-.3],[-1.,-.6]),
 ("03142019","2019-02",[.6,0,.6,.7],[.1,-.5]),
 ("04122019","2019-03",[.6,-.2,.7,.7],[1.,.7]),
 ("05142019","2019-04",[.2,-.1,.2,.4],[.6,.6]),
 ("06132019","2019-05",[-.3,-.3,-.2,-.2],[.1,.1])]
def url(s):return f"https://www.bls.gov/news.release/archives/ximpim_{s}.htm"
def main():
    c=cal.cal.c.clock
    d1=lambda t:c.d1(t+timedelta(hours=1))
    out=[];rev=[]
    for i,((sd,m,x,last),(pd,zone,pm,p),(gd,gzone,gm,g,_)) in enumerate(zip(MXP,PPI,G17[:6],strict=True)):
        assert m==pm==gm
        d=c.date(sd[4:]+sd[:4]);assert (d.replace(day=1)-timedelta(days=1)).strftime("%Y-%m")==m
        t=c.utc(d,8,30);pt=c.utc(c.date(pd[4:]+pd[:4]),8,30)
        gt=c.utc(c.date(gd),9,15)
        out.append(dict(month=m,g17_url=f'https://www.federalreserve.gov/releases/g17/{gd}/g17.pdf#page=1',
            mxp_minus_g17_h1_hours=(c.h1(t)-c.h1(gt))//c.H,mxp_minus_g17_d1_days=(d1(t)-d1(gt))//c.DAY,mxp_url=url(sd),ppi_url=f"https://www.bls.gov/news.release/archives/ppi_{pd}.htm",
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
      rows=out,revisions=rev,collision_g17=sum(r['mxp_minus_g17_d1_days']==0 for r in out),market_data_read=False,no_fit=True,reserve_opened=False),indent=2,sort_keys=True))
if __name__=="__main__":main()

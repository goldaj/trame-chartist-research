"""H1-637: complete first releases for 2019 border-price calendar."""
from datetime import timedelta
from hashlib import sha256
from pathlib import Path
import json
from research.token_grammar.borderbefore_d1 import MXP as EARLY_MXP, PPI as EARLY_PPI, G17, cal
from research.token_grammar.ppirebound19_h1 import LATE as LATE_PPI
from research.token_grammar.borderrebound_d1 import MXP as MXP20
from research.token_grammar.bordercalendar_d1 import early, middle, LAST
PROTOCOL="0df6cd3abc4e7374c74f4d309e222857182afbac"
LATE=[
 ("07162019","2019-06",[-.9,-.3,-.7,-1.1],[0.,-.2]),
 ("08142019","2019-07",[.2,-.1,.2,.2],[-1.1,-.6]),
 ("09132019","2019-08",[-.5,0.,-.6,-.4],[.1,.2]),
 ("10112019","2019-09",[.2,-.1,-.2,-.1],[-.2,-.6]),
 ("11152019","2019-10",[-.5,-.2,-.1,-.3],[.1,-.2]),
 ("12132019","2019-11",[.2,-.1,.2,0.],[-.5,-.1])]
MXP=EARLY_MXP+LATE
PPI=EARLY_PPI+LATE_PPI
FULL=MXP+MXP20+early.MXP+middle.MXP+LAST
def url(s):return f"https://www.bls.gov/news.release/archives/ximpim_{s}.htm"
def main():
    c=cal.cal.c.clock
    d1=lambda t:c.d1(t+timedelta(hours=1))
    assert len(FULL)==len({r[1] for r in FULL})==36
    assert len({r[0] for r in FULL})==36 and all(2019<=int(r[0][4:])<=2021 for r in FULL)
    out=[];rev=[]
    for i,((sd,m,x,last),(pd,zone,pm,p),(gd,gzone,gm,g,_)) in enumerate(zip(MXP,PPI,G17[:12],strict=True)):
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
        if i>=6:
            prev=MXP[i-1]
            for k,old,new in zip(("import","export"),(prev[2][0],prev[2][2]),last):
                if old!=new:rev.append(dict(month=prev[1],series=k,initial=old,later=new,available_at=t.isoformat(),url=url(sd)))

    print(json.dumps(dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      rows=out,editions_total=len(FULL),new_editions=len(LATE),revisions=rev,collision_g17=sum(r['mxp_minus_g17_d1_days']==0 for r in out),market_data_read=False,no_fit=True,reserve_opened=False),indent=2,sort_keys=True))
if __name__=="__main__":main()

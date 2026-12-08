"""D1-545: complete 2021 original US import/export price calendar."""
from datetime import timedelta
from hashlib import sha256
from pathlib import Path
import json
from research.token_grammar import borderprice_d1 as early,borderreopen_h1 as middle
from research.token_grammar.ppioutputlead_h1 import DATA as LATE
from research.token_grammar.ppicalendar21_h1 import DATA as PPI
from research.token_grammar.claimrelease_h1 import E as CLAIMS
from research.token_grammar.claimcalendarcheck_d1 import DATA as HOLIDAY
PROTOCOL="e387b2ac665e2182744cec8d53a4bce0e2e237d9"
LAST=[
 ("09152021","2021-08",[-.3,-.1,.4,.2],[.4,1.1]),
 ("10152021","2021-09",[.4,0,.1,.3],[-.3,.4]),
 ("11162021","2021-10",[1.2,.4,1.5,1.5],[.4,.4]),
 ("12152021","2021-11",[.7,.5,1.,1.],[1.5,1.6])]
def main():
    c=early.cal.cal.c.clock
    d1=lambda t:c.d1(t+timedelta(hours=1))
    out=[];rev=[]
    docs=early.MXP+middle.MXP+LAST
    for i,((sd,m,x,last),(pd,pm,p,*_)) in enumerate(zip(docs,PPI+LATE,strict=True)):
        assert m==pm
        d=c.date(sd[4:]+sd[:4]);assert (d.replace(day=1)-timedelta(days=1)).strftime("%Y-%m")==m
        t=c.utc(d,8,30);pt=c.utc(c.date(pd),8,30)
        out.append(dict(month=m,mxp_url=early.url(sd),ppi_url=f"https://www.bls.gov/news.release/archives/ppi_{pd[4:]}{pd[:4]}.htm",
            mxp_utc=t.isoformat(),ppi_utc=pt.isoformat(),h1_gate=c.h1(t).isoformat(),d1_gate=d1(t).isoformat(),
            mxp_minus_ppi_h1_hours=(c.h1(t)-c.h1(pt))//c.H,mxp_minus_ppi_d1_days=(d1(t)-d1(pt))//c.DAY,
            mxp=dict(zip(("import","import_ex_fuel","export","export_ex_farm"),x)),
            import_diff=round(x[0]-x[1],3),export_diff=round(x[2]-x[3],3),
            ppi_final_demand_sa_pct=p[0],mxp_seasonally_adjusted=False))
        if i>=8:
            prev=docs[i-1]
            for k,old,new in zip(("import","export"),(prev[2][0],prev[2][2]),last):
                if old!=new:rev.append(dict(month=prev[1],series=k,initial=old,later=new,available_at=t.isoformat(),url=early.url(sd)))
    rev.extend([dict(month="2021-08",series="export",initial=.4,later=.3,available_at=out[-2]["mxp_utc"],url=out[-2]["mxp_url"]),
                dict(month="2021-09",series="export",initial=.1,later=.3,previous=.4,available_at=out[-1]["mxp_utc"],url=out[-1]["mxp_url"])])
    known={a.replace("-","") for a,*_ in CLAIMS}|{a for a,s,_ in HOLIDAY if s in ("ETA","OPA") and a.startswith("2021")}
    e={c.utc(c.date(s),8,30).isoformat() for s in known}
    count=lambda f:sum(f(x) for x in out)
    print(json.dumps(dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      rows=out,revisions_in_new_releases=rev,known_claims_pool=len(e),mxp_claims_match=[x["mxp_utc"] for x in out if x["mxp_utc"] in e],
      mxp_before_ppi=count(lambda x:x["mxp_minus_ppi_h1_hours"]<0),same_d1=count(lambda x:x["mxp_minus_ppi_d1_days"]==0),
      import_and_ppi_opposite=count(lambda x:x["mxp"]["import"]*x["ppi_final_demand_sa_pct"]<0),
      market_data_read=False,no_fit=True,reserve_opened=False),indent=2,sort_keys=True))
if __name__=="__main__":main()

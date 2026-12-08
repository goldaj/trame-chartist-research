"""D1-533: same-calendar-day DOL and G.17 do not have the same H1 origin."""
from hashlib import sha256
from pathlib import Path
import json
from industrynormal_d1 import DATA as G17
import claimindustrygap_h1 as first
PROTOCOL="64ea6490b866463d56856c2473bda7c6ee6210a7"
DATA=[
("20190711",None,(209000,-13000,221000),(1723000,27000,1686000)),
("20190815",None,(220000,9000,209000),(1726000,39000,1684000)),
("20190912",None,(204000,-15000,217000),(1670000,-4000,1662000)),
("20191017","20191832",(214000,4000,210000),(1679000,-10000,1684000)),
("20191114","20192016",(225000,14000,211000),(1683000,-10000,1689000)),
("20191212",None,(252000,49000,203000),(1667000,-31000,1693000))]
def main():
    rows=[]
    for (sd,opa,ini,ins),(gd,zone,ref,vals,_) in zip(DATA,G17[6:]):
        d=first.date(sd);g=first.date(gd)
        u=first.utc(d,8,30);v=first.utc(g,9,15)
        assert d.weekday()==3 and v.astimezone(first.ET).tzname()==zone
        a,b=first.h1(u),first.h1(v);p,q=first.d1(u),first.d1(v)
        assert u<v and a<b and p<=q
        i=first.vector(ini,d-5*first.DAY);j=first.vector(ins,d-12*first.DAY)
        pdf=(f"https://www.dol.gov/sites/dolgov/files/OPA/newsreleases/ui-claims/{opa}.pdf" if opa
            else "https://oui.doleta.gov/press/2019/"+sd[4:]+sd[2:4]+".pdf")
        rows.append(dict(claims_pdf=pdf+"#page=1",g17_pdf=f"https://www.federalreserve.gov/releases/g17/{gd}/g17.pdf#page=1",
            claims_release_utc=u.isoformat(),g17_release_utc=v.isoformat(),h1=[a.isoformat(),b.isoformat()],
            d1=[p.isoformat(),q.isoformat()],release_gap_minutes=int((v-u).total_seconds()/60),
            h1_gap_hours=int((b-a)/first.H),d1_gap_days=int((q-p)/first.DAY),same_d1=p==q,
            industrial_reference_month=ref,industrial_total_pct=vals[0],initial_claims=i,insured_claims=j,
            opposed=i["change"]*j["change"]<0))
    print(json.dumps(dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
        timing_module_sha256=sha256(Path(first.__file__).read_bytes()).hexdigest(),
        pairs=rows,n=len(rows),same_d1=sum(x["same_d1"] for x in rows),opposed=sum(x["opposed"] for x in rows),
        no_fit=True,reserve_opened=False),indent=2,sort_keys=True))
if __name__=="__main__":main()

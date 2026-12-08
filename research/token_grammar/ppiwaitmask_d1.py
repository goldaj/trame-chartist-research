"""D1-542: coverage only of PPI-known, companion-production-not-known state."""
from datetime import datetime,timedelta
from hashlib import sha256
from pathlib import Path
import json
from research.token_grammar import ppisupport_d1 as cal
from research.token_grammar import ppirebound19_h1 as c19
from research.token_grammar import industrybase_h1 as c18
PROTOCOL="0a07203d11d3277bd97d6d746515208ffe6f0ad3"
H=timedelta(hours=1);D=24*H
def dates():
    b=cal.c
    q=[]
    for s,month,x,*_ in cal.first21+cal.LATE:
        d=datetime.strptime(s,"%Y%m%d")
        q.append((d.strftime("%m%d%Y"),d.replace(hour=8,tzinfo=b.clock.ET).tzname(),month,x))
    return (b.collect(c19.EARLY+c19.LATE,c19.G17)+b.collect(b.early.PPI+b.LATE,b.G17)
        +b.collect(q,cal.out21+cal.lastout21))
def visible(o,known):return {k:v for t,k,v in known if t<=o}
def audit(source,step,extra,cap):
    clock=cal.c.clock
    def gate(t):
        a=t+extra*H
        return (a+H).replace(minute=0) if step==H else (a+D).replace(hour=0,minute=0)
    # An earlier authentic G.17 report is a state field, not today's unknown value.
    history=[gate(clock.utc(clock.date(a),9,15)) for a,*_ in c18.DATA]
    g=[gate(datetime.fromisoformat(x["g17_utc"])) for x in source]
    p=[gate(datetime.fromisoformat(x["ppi_utc"])) for x in source]
    feed=sorted(history+g)
    embargoes={clock.utc(clock.date(a),8,30).isoformat() for a,*_ in clock.CLAIMS}
    embargoes|={clock.utc(clock.date(a),8,30).isoformat() for a,*_ in c19.late_claims}
    rows=[]
    for j,(x,a,b) in enumerate(zip(source,p,g)):
        end=min(b,a+cap*step) if cap else b
        n=max(0,(end-a)//step)
        origins=[a+k*step for k in range(n)]
        assert all(t<b and t>=a for t in origins)
        prior=[t for t in feed if t<=a]
        assert not origins or prior
        rows.append(dict(month=x["month"],year=a.year,n=n,origins=origins,previous_visible=bool(prior),paired=index_or_none(j),
            previous_g17_age_units=(a-max(prior))//step if prior else None,
            same_known_dol_embargo=x["ppi_utc"] in embargoes))
    prior_ok=[r for r in rows if r["n"] and r["paired"] and r["previous_visible"]]
    buf=20*step
    for r in rows:
        eligible=0
        for o in r["origins"]:
            if not r["paired"] or not r["previous_visible"]:continue
            u=o+step
            cut=u.replace(day=1,hour=0,minute=0,second=0)-buf
            train=[v for v in prior_ok if (v["origins"][-1]+step)<cut]
            eligible+=len(train)>=15 and sum(v["n"] for v in train)>=(720 if step==H else 90)
        r["eligible"]=eligible
    for r in rows:del r["origins"]
    def agg(v):
        return dict(candidate=int(sum(r["n"] for r in v)),candidate_editions=sum(r["n"]>0 for r in v),
          eligible=int(sum(r["eligible"] for r in v)),eligible_editions=sum(r["eligible"]>0 for r in v),
          eligible_known_ties=sum(r["eligible"] for r in v if r["same_known_dol_embargo"]))
    return dict(total=agg(rows),annual={y:agg([z for z in rows if z["year"]==y]) for y in (2019,2020,2021)},rows=rows)
def index_or_none(j):return j>0
def check():
    a=[(1,"previous_g17",5),(2,"ppi",1),(4,"current_g17",10)]
    b=a[:2]+[(6,"current_g17",9)]
    assert [visible(t,a) for t in (0,1,2,3)]==[visible(t,b) for t in (0,1,2,3)]
    assert "current_g17" not in visible(3,a)
def main():
    check();r=dates();assert len(r)==36
    results={name:audit(r,k,g,c) for name,k,g,c in (
       ("h_full",H,1,None),("h_cap",H,1,24),("h_plus_hour_full",H,2,None),
       ("h_plus_hour_cap",H,2,24),("d_full",D,1,None),("d_cap",D,1,2))}
    print(json.dumps(dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
     results=results,no_market_data=True,no_fit=True,reserve_opened=False),indent=2,sort_keys=True))
if __name__=="__main__":main()

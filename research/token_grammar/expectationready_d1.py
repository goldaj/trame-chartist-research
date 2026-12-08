"""D1-578: assemble the full 36-edition 2019–21 SCE timeline."""
from datetime import datetime,timedelta
from hashlib import sha256
from pathlib import Path
from zoneinfo import ZoneInfo
from research.token_grammar.expectationprelude_d1 import DATA as EARLY19
from research.token_grammar.expectationcontinuity_h1 import ALL as CORE,LATE_REPRINT
import json
from research.token_grammar.expectationcurve_d1 import gate
from research.token_grammar.expectationcrisis_d1 import DATA as EARLY, REPRINT as EARLY_REPRINT
from research.token_grammar.expectationyear_h1 import EARLY as Y21A,LATE as Y21B, REPRINT as Y21_REPRINT
P="536048b4b7e0df34fee475adf243e314c76306cd"
LATE19=[
 ("2019-06","2019-07-08",27,27,1,None,198,199),
 ("2019-07","2019-08-12",26,26,-1,-1,197,198),
 ("2019-08","2019-09-09",24,25,0,0,197,198),
 ("2019-09","2019-10-15",25,24,1,None,197,198),
 ("2019-10","2019-11-05",23,24,0,0,199,200),
 ("2019-11","2019-12-09",24,25,-1,-1,198,199)]
ALL=[x[:8] for x in EARLY19]+LATE19+CORE
def support(n,need,keys):
    step=timedelta(hours=1 if n==72 else 24)
    starts=[gate(d)[0]+step if n==72 else gate(d)[1] for _,d,*_ in ALL]
    ends=[x+n*step for x in starts];assert all(x<y for x,y in zip(ends,starts[1:]))
    out={}
    for i,a in enumerate(starts):
        if not keys[i]:continue
        row=out.setdefault(a.year,dict(editions=0,origins=0,eligible_editions=0,eligible_origins=0))
        row["editions"]+=1;row["origins"]+=n;eligible=0
        for j in range(1,n+1):
            o=a+j*step
            cut=o.replace(day=1,hour=0,minute=0,second=0)-20*step
            cnt=sum(b and e<cut for b,e in zip(keys,ends))
            eligible+=cnt>=15 and cnt*n>=need
        row["eligible_editions"]+=int(eligible>0);row["eligible_origins"]+=eligible
    return out
def main():
    months=[12*int(m[:4])+int(m[5:7]) for m,*_ in ALL]
    assert months==list(range(months[0],months[0]+36))
    assert [int(r[1][5:7]) for r in ALL]==list(range(1,13))*3
    obs={m:{1:a,3:b} for m,d,a,b,*_ in ALL}
    rp=[("2019-11","2019-10",3,24)]+EARLY_REPRINT+LATE_REPRINT+Y21_REPRINT
    assert all(prev<cur and x==obs[prev][h] for cur,prev,h,x in rp)
    median=[False]+[True]*(len(ALL)-1)
    unc=[False]+[all(k is not None for k in (x[4],x[5],y[4],y[5])) for x,y in zip(ALL,ALL[1:])]
    h=timedelta(hours=1);rows=[];prior=None
    for m,d,a,b,u,v,la,lb in ALL:
        e,j=gate(d)
        rows.append(dict(month=m,release_date_ny=d,source=f"https://www.newyorkfed.org/newsevents/news/research/{d[:4]}/{d.replace('-','')}",
          median_lines=[la,lb],inflation_medians_tenths=[a,b],uncertainty_directions=[u,v],
          slope_tenths=a-b,slope_change_tenths=None if prior is None else a-b-prior,
          gate_h1=(e+h).isoformat(),gate_d1=j.isoformat()))
        prior=a-b
    horizons={k:dict(medians=support(n,need,median),uncertainty=support(n,need,unc))
              for k,n,need in (("h1",72,720),("d1",6,90))}
    assert all(all(a[2019]["eligible_origins"]==0 for a in b.values()) for b in horizons.values())
    eligible_years={k:{b:[y for y,r in obs.items() if r["eligible_origins"]>0]
                        for b,obs in arm.items()} for k,arm in horizons.items()}
    tz=ZoneInfo("America/New_York")
    ts=[datetime.fromisoformat(r["release_date_ny"]).replace(tzinfo=tz) for r in rows]
    tue=[x.date().isoformat() for x in ts if x.weekday()==1]
    near=[x.date().isoformat() for x in ts if x.utcoffset()!=(x-timedelta(days=7)).utcoffset()]
    # Each one-decimal level lies within +/-5 hundredths; the contemporaneous change of 2 hundredths is feasible.
    assert 10*(24-23)-10<=2<=10*(24-23)+10
    print(json.dumps(dict(protocol=P,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      rows=rows,reprints=rp,horizons=horizons,eligible_monitor_years=eligible_years,tuesday_releases=tue,releases_with_offset_change_in_prior_week=near,
      november_2019_one_year_change_hundredths={"headline_difference":10,"explicit_reported":2,"compatible_rounding_bounds":[0,20]},
      historical_uncertainty_language_conflict="2020-07 press says 3y steady, 2020-08 press implies prior increase",
      no_fit=True,reserve_opened=False),indent=2,sort_keys=True))
if __name__=="__main__":main()

"""H1-661: build continuous 2020–21 SCE timeline and qualify chronological support."""
from datetime import timedelta
from hashlib import sha256
from pathlib import Path
import json
from research.token_grammar.expectationcurve_d1 import gate
from research.token_grammar.expectationcrisis_d1 import DATA as EARLY, REPRINT as EARLY_REPRINT
from research.token_grammar.expectationyear_h1 import EARLY as Y21A,LATE as Y21B, REPRINT as Y21_REPRINT
P="9c2578406bddf5c3dd353a2ab9ce052a53b43f26"
LATE=[
 ("2020-06","2020-07-13",27,25,-1,-1,198,199),
 ("2020-07","2020-08-10",29,27,1,0,198,199),
 ("2020-08","2020-09-14",30,30,1,1,198,199),
 ("2020-09","2020-10-13",30,27,-1,1,198,199),
 ("2020-10","2020-11-09",28,27,-1,-1,198,199),
 ("2020-11","2020-12-14",30,28,0,1,198,200)]
LATE_REPRINT=[("2020-06","2020-05",1,30),("2020-06","2020-05",3,26),
 ("2020-07","2020-06",1,27),("2020-07","2020-06",3,25),("2020-09","2020-07",3,27),
 ("2020-10","2020-09",1,30),("2020-12","2020-11",3,28)]
ALL=EARLY+LATE+Y21A+Y21B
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
    assert months==list(range(months[0],months[0]+24))
    assert [int(r[1][5:7]) for r in ALL]==list(range(1,13))*2
    obs={m:{1:a,3:b} for m,d,a,b,*_ in ALL}
    rp=EARLY_REPRINT+LATE_REPRINT+Y21_REPRINT
    assert all(prev<cur and x==obs[prev][h] for cur,prev,h,x in rp)
    median=[False]+[True]*23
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
    assert all(all(a[2020]["eligible_origins"]==0 for a in b.values()) for b in horizons.values())
    print(json.dumps(dict(protocol=P,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      rows=rows,reprints=rp,horizons=horizons,training_veto_two_monitor_years=True,
      historical_uncertainty_language_conflict="2020-07 press says 3y steady, 2020-08 press implies prior increase",
      no_fit=True,reserve_opened=False),indent=2,sort_keys=True))
if __name__=="__main__":main()

"""H1-659: chronological first-press SCE calendar for release year 2021."""
from datetime import timedelta,datetime
from hashlib import sha256
import json
from pathlib import Path
from research.token_grammar.expectationcurve_d1 import gate, DATA as LATE, REPRINT as TAIL_REPRINT, BASE
P="863990de70dc9a6a41924e3b6ba2375fdabef5fe"
EARLY=[
 ("2020-12","2021-01-11",30,30,1,1,197,199),
 ("2021-01","2021-02-08",30,30,0,0,198,199),
 ("2021-02","2021-03-08",31,30,1,-1,198,200),
 ("2021-03","2021-04-12",32,31,0,1,198,200),
 ("2021-04","2021-05-10",34,31,-1,-1,197,198),
 ("2021-05","2021-06-14",40,36,1,1,198,201),
 ("2021-06","2021-07-12",48,36,1,0,198,199),
 ("2021-07","2021-08-09",48,37,-1,-1,198,200),
]
REPRINT=[("2021-02","2021-01",1,30),("2021-04","2021-03",1,32),
         ("2021-05","2021-04",3,31),("2021-07","2021-06",3,36)]+TAIL_REPRINT
def main():
    data=EARLY+LATE;assert [int(d[5:7]) for m,d,*_ in data]==list(range(1,13))
    obs={m:{1:short,3:long} for m,d,short,long,*_ in data}
    assert all(prev<cur and x==obs[prev][h] for cur,prev,h,x in REPRINT)
    h=timedelta(hours=1);days=24*h;previous=None;r=[];f=[[],[]]
    for m,d,a,b,u,v,la,lb in data:
        assert d.startswith("2021-") and datetime.fromisoformat(d).weekday() in (0,1)
        end,j1=gate(d);h1=end+h;p=a-b;delta=None if previous is None else p-previous
        for i,k in enumerate((u,v)):
            if delta is not None and delta*k<0:f[i].append(m)
        r.append(dict(month=m,release_date_ny=d,source=BASE+d.replace("-",""),median_lines=[la,lb],
          upper_publication_bound=end.isoformat(),gate_h1=h1.isoformat(),gate_d1=j1.isoformat(),
          inflation_medians_tenths=[a,b],uncertainty_directions=[u,v],slope_tenths=p,slope_change_tenths=delta))
        previous=p
    boundaries=[[datetime.fromisoformat(q[arm]) for q in r] for arm in ("gate_h1","gate_d1")]
    for b,n in zip(boundaries,(72*h,6*days)):assert all(x+n<y for x,y in zip(b,b[1:]))
    assert [datetime.fromisoformat(row["upper_publication_bound"]).hour for row in r]==[5,5,5,4,4,4,4,4,4,4,5,5]
    print(json.dumps(dict(protocol=P,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      releases=r,reprinted_medians=REPRINT,matching_reprints=len(REPRINT),strictly_opposed_uncertainty_months=f,
      upper_bound_after_stale_control={"h1":11*72,"d1":11*6},max_possible_train_editions=11,
      actual_fit_origins=0,exact_hour_confirmed=False,no_fit=True,reserve_opened=False),indent=2,sort_keys=True))
if __name__=="__main__":main()

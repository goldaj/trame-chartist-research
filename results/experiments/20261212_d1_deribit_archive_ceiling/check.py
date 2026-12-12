from datetime import datetime,timezone
from pathlib import Path
import numpy as np,json
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read
from research.trame_parallel.valid_midnight_marker import check_midnight
H=3600;D=24*H
def date(s):return int(datetime.fromisoformat(s).replace(tzinfo=timezone.utc).timestamp())
actual={date(x) for x in ("2019-08-01","2020-03-01","2021-06-01","2019-10-01","2019-12-01","2020-04-01","2020-07-01","2020-10-01","2021-02-01","2021-04-01","2021-10-01")}
days={date(f"{y}-{m:02d}-01") for y in range(2019,2022) for m in range(1,13) if y>2019 or m>=4}
assert len(days)==33 and len(actual)==11 and actual<=days
d,pin=tr.daily_record(Path("."),38)
t,y,p,q=[d[k] for k in ("t","y","prior","additive")]
assert len(t)==1826 and t.max()<1640995200 and pin=="d3a7e4f0c5a511cc44ee367ad127800241e4e583b856468f699481f81c94ec2b"
ht,hx=read("H1",Path("input"),H);x=dict(zip(ht,hx[:,3]))
check_midnight(date("2021-11-07"))
assert all(t0%D==0 and all(t0-j*H in x for j in range(48)) and bool(z)==(x[t0]>x[t0-D]) for t0,z in zip(t,y))
b=q>p;y=y.astype(bool);o=t-D
def ba(h):return float((h[y].mean()+(~h[~y]).mean())/2)
def calc(s):
    k=np.isin(o,list(s));assert k.sum()==len(s)
    return dict(n=int(k.sum()),errors=int((k&(b!=y)).sum()),ba=ba(np.where(k,y,b)))
r={k:calc(v) for k,v in (("actual",{u+D for u in actual}),("theory",{u+D for u in days}),
                         ("theory-delayed",{u+2*D for u in days}),("theory-both",{u+k*D for u in days for k in (1,2)}))}
print(json.dumps(dict(baseline=ba(b),total=len(o),out=r),sort_keys=True))

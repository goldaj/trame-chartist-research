import json,sys,numpy as np
from research.token_grammar.wickchoir import summary
p=np.load(sys.argv[1])
t,y,prior=(p[k] for k in ("t","y","prior"));y=y.astype(bool)
assert len(t)==1826 and t.max()<int(np.datetime64('2022-01-01','s').astype(int))
arms={name:p[name] for name in ('base','route_front','route_duration','route_histogram','route_masked')}
arms["cross"]=p["route_best_only"]
s=summary(t,y,prior,arms)
bd=arms["base"]>prior;ad=arms["cross"]>prior
fix=(bd!=y)&(ad==y);harm=(bd==y)&(ad!=y)
s["fixes"]=[int(np.count_nonzero(m&fix)) for m in ((~y),y)]
s["harms"]=[int(np.count_nonzero(m&harm)) for m in ((~y),y)]
year=t.astype("datetime64[s]").astype("datetime64[Y]").astype(str)
ba=lambda b,a:.5*sum(b[a==i].mean() for i in [False,True])
s["left_out_year_pp"]={k:100*float(ba((ad==y)[year!=k],y[year!=k])-ba((bd==y)[year!=k],y[year!=k])) for k in sorted(set(year))}
print(json.dumps(s,sort_keys=True,indent=2))

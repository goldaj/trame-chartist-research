"""D1-581: audit overlapping and stale macro release calendars, without market data."""
from bisect import bisect_left
from collections import Counter
from datetime import datetime,timedelta
from hashlib import sha256
from pathlib import Path
from statistics import median
import json
from research.token_grammar.expectationcurve_d1 import gate as scegate
from research.token_grammar.expectationready_d1 import ALL
from research.token_grammar.jobflowfull_h1 import DATA,utc,H,D,gate
P="67f7480b1dad7d3f41e09e4ff977e7c263650811"
def releases(k):
    s=[(scegate(d)[0]+H if k==H else scegate(d)[1],m) for m,d,*_ in ALL]
    j=[(gate(utc(d,10,0),k),m) for d,_,m,*_ in DATA]
    assert len(s)==len(j)==36
    return s,j
def latest(stamps,o):return bisect_left(stamps,o)-1
def audit(roots,second,k,n,minn,overlap=False):
    ends=[d+n*k for d,m in roots];stamp=[x[0] for x in second]
    assert all(x<y[0] for x,y in zip(ends,roots[1:]))
    counts=Counter();ages=[];changed=0;pairs=set();rows=[];valid=[];sames=0
    for i,(day,m) in enumerate(roots):
        these=[]
        if i:
            for z in range(1,n+1):
                o=day+z*k;j=latest(stamp,o)
                if j<=0:continue
                age=o-stamp[j]
                if age>(n*k if overlap else 45*D):continue
                these.append((o,j));ages.append(age/k);sames+=(m==second[j][1]);pairs.add((i,j))
        changed+=len(set(j for o,j in these))>1
        counts[day.year]+=len(these)
        valid.append(these)
    complete=[len(w)==n for w in valid]
    mon=Counter();episodes=Counter()
    for i,w in enumerate(valid):
        if not w:continue
        kept=0
        for o,j in w:
            start=o.replace(day=1,hour=0,minute=0,second=0)-20*k
            trains=sum(full and last<start for full,last in zip(complete,ends))
            kept+=trains>=15 and trains*n>=minn
        mon[o.year]+=kept
        episodes[o.year]+=int(kept>0)
        rows.append(dict(anchor_gate=roots[i][0].isoformat(),anchor_month=roots[i][1],
                         second_gates=[stamp[j].isoformat() for j in sorted({j for o,j in w})],
                         count=len(w),monitor=kept))
    return dict(raw_origins_by_year=dict(counts),monitor_origins_by_year=dict(mon),
      monitor_episodes_by_year=dict(episodes),complete_anchors=sum(complete),
      possible_two_monitor_years=sum(v>0 for v in mon.values())>=2,
      raw_distinct_episode_pairs=len(pairs),windows_with_other_release_switch=changed,
      references_same_month=sames,secondary_age_steps=[min(ages),median(ages),max(ages)] if ages else [],
      anchor_windows=rows)
def check():
    assert latest([0,5,9],5)==0 and latest([0,5,9],6)==1
    assert latest([0,5,9],6)==latest([0,5,99],6)
def main():
    check();out={}
    for name,k,n,minn in (("h1",H,72,720),("d1",D,6,90)):
        s,j=releases(k)
        both=audit(s,j,k,n,minn,True);other=audit(j,s,k,n,minn,True)
        assert sum(both["raw_origins_by_year"].values())==sum(other["raw_origins_by_year"].values())
        out[name]=dict(sce_anchor=audit(s,j,k,n,minn),jolts_anchor=audit(j,s,k,n,minn),
           simultaneous_sce_anchor=both,simultaneous_jolts_anchor=other,
           exact_gate_collisions=len(set(x[0] for x in s)&set(x[0] for x in j)),
           same_gate_utc_days=len(set(x[0].date() for x in s)&set(x[0].date() for x in j)))
    print(json.dumps(dict(protocol=P,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      audit=out,price_read=False,no_fit=True,reserve_opened=False),indent=2,sort_keys=True))
if __name__=="__main__":main()

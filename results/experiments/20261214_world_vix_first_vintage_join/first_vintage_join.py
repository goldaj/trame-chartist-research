from datetime import date, datetime, time, timedelta, timezone
from decimal import Decimal
from collections import defaultdict
import json

CUT=date(2022,1,1)
DAY=timedelta(days=1)

def first(rows):
    by=defaultdict(list)
    for r in rows:
        obs=date.fromisoformat(r["observation_date"])
        vint=date.fromisoformat(r["realtime_start_date"])
        if obs>=CUT or vint>=CUT:
            continue
        if vint<obs:
            raise ValueError("archive antérieure à l’observation")
        by[obs].append((vint,r))
    out={}
    for obs,L in by.items():
        d=min(t for t,_ in L)
        q={Decimal(r["value"]) for v,r in L if v==d}
        if len(q)!=1 or not all(v.is_finite() and v>0 for v in q):
            raise ValueError("première édition ambiguë ou invalide")
        out[obs]=(d,q.pop())
    return out

def join(A,B,origins):
    a=first(A);b=first(B)
    events=sorted((max(a[d][0],b[d][0])+DAY,d,a[d],b[d]) for d in a.keys()&b.keys())
    previous=None;p=0;best=None
    for o in origins:
        if o.tzinfo is None or o.utcoffset()!=timedelta(0) or o.date()>=CUT:
            raise ValueError("origine hors périmètre UTC")
        if previous is not None and o<previous:
            raise ValueError("origines non ordonnées")
        previous=o
        while p<len(events) and events[p][0]<=o.date():
            z=events[p]
            if best is None or z[1]>best[1]:best=z
            p+=1
        if best is None:
            yield None
        else:
            d,obs,am,bm=best
            yield {"usable_from": datetime.combine(d,time(),timezone.utc).isoformat(),
                   "age_days_since_observation": (o.date()-obs).days,
                   "age_days_since_available": (o.date()-d).days,
                   "relative_spread": float(am[1]/bm[1]-1)}
def fixtures():
    def r(d,v,x):return dict(observation_date=d,realtime_start_date=v,value=x)
    A=[r("2021-03-01","2021-03-01","20"),r("2021-03-02","2021-03-02","30"),
       r("2021-03-01","2021-03-04","200"),r("2022-01-03","2022-01-03","ignored")]
    B=[r("2021-03-02","2021-03-05","25"),r("2021-03-01","2021-03-03","25"),
       r("2021-03-03","2022-01-03","ignored")]
    O=[datetime.fromisoformat(d+"+00:00") for d in
       ("2021-03-03T23:59","2021-03-04T00:00","2021-03-05T00:00","2021-03-06T00:00")]
    result=list(join(A,B,O))
    assert result[0] is None
    assert [z["relative_spread"] for z in result[1:]]==[-.2,-.2,.2]
    assert [z["age_days_since_available"] for z in result[1:]]==[0,1,0]
    assert result[1]["age_days_since_observation"]==3
    assert result[2]["age_days_since_observation"]==4
    try:first([A[0],r("2021-03-01","2021-03-01","15")])
    except ValueError:pass
    else:raise AssertionError("millésime ambigu non rejeté")
    try:list(join(A,B,[datetime(2022,1,1,tzinfo=timezone.utc)]))
    except ValueError:pass
    else:raise AssertionError("réserve non rejetée")
    return {"preavailability_none":True,"asymmetric_vintage_delay":True,"revision_preserves_first":True,
            "old_pair_ages_without_update":True,"conflicting_first_rejected":True,"reserved_dates_rejected":True}

if __name__=="__main__":
    print(json.dumps(fixtures(),indent=2))

"""D1-536: count causal coverage without loading any market observations."""
from datetime import datetime,timedelta
from hashlib import sha256
from pathlib import Path
import json
from research.token_grammar import ppicrisislate_d1 as c
from research.token_grammar.ppicalendar21_h1 import DATA as first21,LATE
from research.token_grammar.industryclock_h1 import DATA as out21
from research.token_grammar.industrialmix_d1 import DATA as lastout21
PROTOCOL="f7e19e60f76cc4648c9fb08dd5f18358fc7110ef"
DAY=timedelta(days=1)
def main():
    first=c.collect(c.early.PPI,c.G17[:6]);last=c.collect(c.LATE,c.G17[6:])
    raw=[]
    for s,month,x,*_ in first21+LATE:
        d=datetime.strptime(s,"%Y%m%d")
        zone=d.replace(hour=8,minute=30,tzinfo=c.clock.ET).tzname()
        raw.append((d.strftime("%m%d%Y"),zone,month,x))
    nxt=c.collect(raw,out21+lastout21)
    assert len(first+last+nxt)==24
    rows=[]
    for z in first+last+nxt:
        dates=[datetime.fromisoformat(z[key]) for key in ("ppi_utc","g17_utc")]
        starts=[c.clock.d1(a+timedelta(hours=1)) for a in dates]
        start=max(starts);y=start.year
        ts=[start+(j+1)*DAY for j in range(6)]
        assert all(t.year<=2021 for t in ts)
        rows.append(dict(month=z["month"],earliest=min(starts),start=start,publication_year=y,targets=ts,
                       ppi_url=z["ppi_url"],g17_url=z["g17_url"],same=starts[0]==starts[1],
                       earlier_days=(max(starts)-min(starts)).days,sign=z["ppi"]["total"]*z["g17_total"]>0))
    assert rows==sorted(rows,key=lambda a:a["start"])
    allts=[t for r in rows for t in r["targets"]]
    assert len(allts)==len(set(allts))==144
    for a in rows:
        counts=[]
        for t in a["targets"]:
            cut=t.replace(day=1,hour=0,minute=0,second=0)-20*DAY
            cnt=sum(r["targets"][-1]<cut for r in rows)
            counts.append(cnt)
        a["prior_complete_train_counts"]=counts
        a["n_test_origins"]=sum(z>=15 and z*6>=90 for z in counts)
    def agg(y):
        r=[x for x in rows if x["publication_year"]==y]
        return dict(total=len(r),same_day=sum(x["same"] for x in r),
            eligible_pairs=sum(x["n_test_origins"]>0 for x in r),
            eligible_origins=sum(x["n_test_origins"] for x in r),
            eligible_opposed=sum(x["n_test_origins"]>0 and not x["sign"] for x in r),
            premature_origins=sum(x["earlier_days"] for x in r))
    print(json.dumps(dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
        years={y:agg(y) for y in (2020,2021)},rows=rows,no_fit=True,prices_read=False,reserve_opened=False),
        default=lambda x:x.isoformat(),indent=2,sort_keys=True))
if __name__=="__main__":main()

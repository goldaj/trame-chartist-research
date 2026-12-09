"""Verify the assembled JOLTS vintage calendar and causal joins."""
from datetime import datetime,timedelta
from pathlib import Path
import json
def parse(x):return datetime.fromisoformat(x.replace("Z","+00:00"))
src=json.loads(Path(__file__).with_name("corpus.json").read_text())
r=src["rows"]
assert len(r)==82
assert [x["period"] for x in r]==[f"{2015+i//12}-{1+i%12:02}" for i in range(82)]
ord_counts={"train":0,"monitor":0}
changed={"train":0,"monitor":0}
hidden={"train":0,"monitor":0}
for i,x in enumerate(r):
    t=parse(x["release_utc"])
    assert t.year<2022 and (i==0 or t>parse(r[i-1]["release_utc"]))
    assert parse(x["first_h1_utc"])==t.replace(minute=0,second=0)+timedelta(hours=1)
    assert x["first_d1_utc"]==(t.date()+timedelta(days=1)).isoformat()
    p="train" if t.year<2017 else "monitor";assert p==x["partition"]
    ordinary=i>0 and not x["annual_benchmark_notice"];assert ordinary==x["ordinary_revision"]
    if not ordinary:continue
    ord_counts[p]+=1
    for k in ("quits","layoffs"):
        prev=r[i-1][k];cur=x[k]
        d=cur["previous_thousands"]-prev["current_thousands"]
        assert cur["revision_relative_pct"]==100*d/prev["current_thousands"]
        assert cur["revision_rate_pp"]==round(cur["previous_pct"]-prev["current_pct"],1)
        changed[p]+=d!=0;hidden[p]+=d!=0 and cur["revision_rate_pp"]==0
assert ord_counts=={"train":20,"monitor":55} and changed=={"train":40,"monitor":108} and hidden=={"train":32,"monitor":88}
print(ord_counts,changed,hidden)

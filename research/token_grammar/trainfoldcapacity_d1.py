"""D1-633: pre-2017 chronological fold capacity, timestamps only."""
from collections import Counter
import csv,gzip
from datetime import datetime
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
PROTOCOL="9543223ffbbc3db1fdbe60e2a9d5846082298ec4"
LIMIT=int(np.datetime64("2017-01-01","s").astype("int64"))
def days(t,limit):
    t=t[t<limit]
    raw,c=np.unique(t//tr.DAY,return_counts=True)
    full=raw[c==24]
    k=np.arange(21,len(full))
    return raw,full,full[k][full[k]-full[k-21]==21]
def folds(t,mintrain):
    m=(t.astype("datetime64[D]")).astype("datetime64[M]")
    out=[]
    for month in np.unique(m):
        start=int(month.astype("datetime64[D]").astype(int))
        trn=int((t<start-20).sum());nev=int((m==month).sum())
        if trn>=mintrain:
            assert np.max(t[t<start-20])<np.min(t[m==month])-20
            out.append((str(month),trn,nev))
    return dict(n_folds=len(out),n_origins=sum(r[2] for r in out),
      years=dict(sorted({y:sum(r[2] for r in out if r[0][:4]==y) for y in {r[0][:4] for r in out}}.items())),
      first=out[0] if out else None,last=out[-1] if out else None)
def check():
    t=np.arange(30*24)*tr.H1;lim=28*tr.DAY
    R,F,K=days(t,lim);np.testing.assert_equal(K,np.arange(21,28))
    u=t.copy();u[28*24:]+=48*tr.H1
    np.testing.assert_equal(days(u,lim)[2],K)
    assert days(np.delete(t,3*24+23),lim)[2].size==3
def date(i):return str(np.datetime64(int(i),"D"))
def run(out):
    check();p=tr.files(Path("input"),"H1")[0];source=sha256(p.read_bytes()).hexdigest();assert source==tr.SOURCE
    ts=[]
    with gzip.open(p,"rt",encoding="utf-8",newline="") as f:
        r=csv.reader(f);assert next(r)[0]=="datetime_utc"
        for row in r:
            z=int(datetime.fromisoformat(row[0]).timestamp())
            if z>=LIMIT:break
            assert row[0].endswith("+00:00") and z%tr.H1==0 and (not ts or z>ts[-1])
            ts.append(z)
    raw,full,eligible=days(np.array(ts),LIMIT)
    # Day identifiers above refer to UTC session start; a target is known at next midnight.
    eligible=eligible+1
    eligible=eligible[eligible<LIMIT//tr.DAY]
    y,_=np.unique(eligible.astype("datetime64[D]").astype("datetime64[Y]"),return_counts=True)
    years={str(a):int((eligible.astype("datetime64[D]").astype("datetime64[Y]")==a).sum()) for a in y}
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),h1_sha256=source,
      utc_sessions=int(len(raw)),span_sessions=int(raw[-1]-raw[0]+1),complete_sessions=int(len(full)),eligible=int(len(eligible)),
      first_target=date(eligible[0]),last_target=date(eligible[-1]),years=years,
      folds={str(n):folds(eligible,n) for n in (90,365,730)})
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))

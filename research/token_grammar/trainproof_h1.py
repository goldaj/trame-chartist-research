"""H1-718: audit pre-2017 timestamps and candidate archives without labels."""
from collections import Counter
import csv,gzip
from datetime import datetime
from hashlib import sha256
import json
from pathlib import Path
import tempfile
import numpy as np
from research.token_grammar import triscope as tr
PROTOCOL="99dc6783f9cda343252f93fe849332eb0a0048bf"
LIMIT=int(np.datetime64("2017-01-01","s").astype("int64"))
START=LIMIT
def inspect(f):
    with np.load(f,allow_pickle=False) as a:
        d=dict(n_fields=len(a.files),training_pair={"t_train","pred_train"}.issubset(a.files))
        if "t" not in a:
            return dict(d,kind="missing_t")
        t=a["t"]
        if t.ndim!=1 or not t.size or t.dtype.kind not in "iu":
            return dict(d,kind="invalid_t")
        mn,mx=int(t.min()),int(t.max())
        return dict(d,kind="train_t" if mn<START else "monitor_only",length=len(t),min_t=mn,max_t=mx)

def target(t,limit):
    t=t[t<limit]
    return t[16:][t[16:]-t[:-16]==16*tr.H1]
def folds(t,n):
    m=t.astype("datetime64[s]").astype("datetime64[M]")
    rows=[]
    for a in np.unique(m):
        start=int(a.astype("datetime64[s]").astype(int))
        trn=t[t<start-20*tr.H1];vals=t[m==a]
        if len(trn)>=n:
            assert trn[-1]<vals[0]-20*tr.H1
            rows.append((str(a),len(trn),len(vals)))
    return dict(n_months=len(rows),origins=sum(r[2] for r in rows),
                first=rows[0] if rows else None,last=rows[-1] if rows else None)
def check():
    t=np.arange(30)*tr.H1
    np.testing.assert_equal(target(t,25*tr.H1),t[16:25])
    assert not len(target(np.delete(t,10),25*tr.H1))
    u=t.copy();u[25:]+=100*tr.H1
    np.testing.assert_equal(target(t,25*tr.H1),target(u,25*tr.H1))
    with tempfile.TemporaryDirectory() as z:
        f=Path(z)/"f.npz"
        np.savez(f,t=np.array([START,START+3600]),y=np.array([object(),object()]))
        assert inspect(f)["kind"]=="monitor_only"
        np.savez(f,t=np.array([START-3600,START]),y=np.array([object(),object()]))
        assert inspect(f)["kind"]=="train_t"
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
    tt=target(np.array(ts)+tr.H1,LIMIT)
    counts=Counter();lengths=Counter();candidate=[];paths=[]
    for n in range(1,718):
        root=Path(f"exotic{n:02}")
        f=next((x for x in (root/"a/private_predictions.npz",root/"private_predictions.npz") if x.is_file()),None)
        if f is None:
            counts["missing_path"]+=1;continue
        try:q=inspect(f)
        except (ValueError,OSError,EOFError):
            counts["unreadable"]+=1;continue
        paths.append(str(f));counts[q["kind"]]+=1
        if "length" in q:lengths[str(q["length"])]+=1
        if q["training_pair"] or q["kind"]=="train_t":candidate.append(n)
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=source,archive_paths_sha256=sha256(json.dumps(paths).encode()).hexdigest(),archive_counts=dict(counts),
      archive_lengths=dict(lengths),candidate_cycles=candidate,eligible_hours=len(tt),first_eligible=str(np.datetime64(int(tt[0]),"s")),
      last_eligible=str(np.datetime64(int(tt[-1]),"s")),folds={str(n):folds(tt,n) for n in (720,4380,8760)}),sort_keys=True,indent=2)+"\n")
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))

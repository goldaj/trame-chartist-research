"""D1-631: inspect timestamp coverage and member names, never forecasts."""
from collections import Counter
from hashlib import sha256
import json
from pathlib import Path
import tempfile
import numpy as np
PROTOCOL="edfa807a91b7d596b52850fcc3817ed717814d2c"
START=int(np.datetime64("2017-01-01","s").astype("int64"))
END=int(np.datetime64("2022-01-01","s").astype("int64"))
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
def check():
    with tempfile.TemporaryDirectory() as z:
        f=Path(z)/"f.npz"
        np.savez(f,t=np.array([START-86400,START]),y=np.array([object(),object()]))
        assert inspect(f)["kind"]=="train_t" # object serialization would fail on loading y
        np.savez(f,t=np.array([START,START+86400]),y=np.array([object(),object()]))
        assert inspect(f)["kind"]=="monitor_only"
        np.savez(f,t=np.array([START]),t_train=[START-1],pred_train=np.array([object()]))
        assert inspect(f)["training_pair"]
def run(out):
    check(); counts=Counter(); shape=Counter(); end=Counter(); minima=Counter(); inspected=[]; candidates=[]
    for n in range(1,631):
        d=Path(f"daily{n:02}")
        f=next((x for x in (d/"private_predictions.npz",d/"a/private_predictions.npz") if x.is_file()),None)
        if f is None: counts["missing_file"]+=1;continue
        try: q=inspect(f)
        except (ValueError,OSError,EOFError) as e:
            counts["unreadable"]+=1;continue
        counts[q["kind"]]+=1;inspected.append(str(f))
        if "min_t" in q:
            shape[str(q["length"])]+=1
            minima[str(np.datetime64(q["min_t"],"s").astype("datetime64[D]"))]+=1
            end[str(np.datetime64(q["max_t"],"s").astype("datetime64[D]"))]+=1
            if q["max_t"]>END: counts["after_2021_session_close"]+=1
        if q["training_pair"] or q["kind"]=="train_t":candidates.append(n)
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      archive_paths_sha256=sha256(json.dumps(inspected).encode()).hexdigest(),counts=dict(counts),row_counts=dict(shape),
      earliest_target_dates=dict(minima),latest_target_dates=dict(end),candidate_cycles=candidates),sort_keys=True,indent=2)+"\n")
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))

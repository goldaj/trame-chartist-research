from datetime import datetime, timedelta, timezone
from zoneinfo import ZoneInfo
from pathlib import Path
import hashlib, json, sys, numpy as np

DATES = ("2021-01-12", "2021-02-10", "2021-03-10", "2021-04-12",
         "2021-05-12", "2021-06-09", "2021-07-12", "2021-08-11",
         "2021-09-08", "2021-10-12", "2021-11-09", "2021-12-08")
D = 86400
f = Path(sys.argv[1]) / "daily39/private_predictions.npz"
assert hashlib.sha256(f.read_bytes()).hexdigest() == "2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383"
a = np.load(f)
t = a["t"]
assert (t < 1640995200).all()
origin = (t//D - 1)*D
select = (origin >= 1609459200) & (origin <= 1640822400)
origin = origin[select]
assert np.array_equal(origin, np.arange(1609459200, 1640822400+D, D))
y = a["y"][select].astype(bool)
pred = (a["additive"] > a["prior"])[select]
assert (int((~y).sum()), int(y.sum())) == (178, 186)

def activation(date):
    local = datetime.fromisoformat(date).replace(tzinfo=ZoneInfo("America/New_York")) + timedelta(days=1)
    utc = int(local.astimezone(timezone.utc).timestamp())
    return ((utc + D - 1)//D)*D

def ba(p):
    return float((p[y].mean() + (~p[~y]).mean())/2)

def counts(mask):
    return [int((mask & ~y).sum()), int((mask & y).sum())]

b = ba(pred)
masks = {}
for span in (1, 3):
    window = {activation(s) + d*D for s in DATES for d in range(span)}
    mask = np.isin(origin, list(window))
    corrected = pred.copy()
    corrected[mask] = y[mask]
    n = int(mask.sum())
    masks[span] = dict(origins=n, class_counts=counts(mask), errors=counts(mask & (pred != y)),
                       hindsight_ceiling=ba(corrected), count_only_ceiling=min(1., b+n/(2*178)))
print(json.dumps(dict(baseline=b, samples=counts(np.ones(len(y), dtype=bool)), masks=masks), indent=2))

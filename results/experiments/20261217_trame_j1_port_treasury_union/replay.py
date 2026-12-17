from datetime import datetime, timedelta, timezone
from zoneinfo import ZoneInfo
from pathlib import Path
import hashlib, json, math, sys
import numpy as np

P = ("02-17","03-16","04-14","05-13","06-15","07-14","08-17","09-15","10-19","11-18","12-20")
T = ("01-12","02-10","03-10","04-12","05-12","06-09","07-12","08-11","09-08","10-12","11-09","12-08")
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
n = [int((~y).sum()), int(y.sum())]
assert n == [178,186]
def mask(dates, zone):
    times = (datetime.fromisoformat("2021-"+s).replace(tzinfo=ZoneInfo(zone)) + timedelta(days=1) for s in dates)
    ends = [((int(t.astimezone(timezone.utc).timestamp())+D-1)//D)*D for t in times]
    return np.isin(origin,ends)
p,t = mask(P,"America/Los_Angeles"),mask(T,"America/New_York")
def counts(mask):
    return [int((mask & ~y).sum()),int((mask & y).sum())]
def stats(m):
    return dict(origins=int(m.sum()), errors=counts(m & (pred != y)))
b = ((~pred[~y]).mean()+pred[y].mean())/2
u = p|t
errors = counts(u & (pred != y))
ceiling = b + sum(e/(2*k) for e,k in zip(errors,n))
need = max(0,math.ceil((.60-ceiling)*2*min(n)))
print(json.dumps(dict(baseline=b, treasury_only=stats(t&~p), port_only=stats(p&~t),
 intersection=stats(p&t), union=stats(u), oracle=ceiling, min_extra_repairs=need),indent=2))

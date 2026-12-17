from datetime import datetime, timedelta, timezone
from zoneinfo import ZoneInfo
from pathlib import Path
import hashlib, json, sys, numpy as np
release=["2021-02-17","2021-03-16","2021-04-14","2021-05-13","2021-06-15","2021-07-14","2021-08-17","2021-09-15","2021-10-19","2021-11-18","2021-12-20"]
f=Path(sys.argv[1])/"daily39/private_predictions.npz"
assert hashlib.sha256(f.read_bytes()).hexdigest()=="2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383"
a=np.load(f);D=86400;t=a["t"];assert (t<1640995200).all()
origin=(t//D-1)*D
match=(origin>=1609459200)&(origin<1640995200)
y=a["y"][match].astype(bool)
pred=(a["additive"]>a["prior"])[match]
def boundary(s):
    safe=datetime.fromisoformat(s).replace(tzinfo=ZoneInfo("America/Los_Angeles"))+timedelta(days=1)
    return ((int(safe.astimezone(timezone.utc).timestamp())//D)+1)*D
active=np.isin(origin[match],[boundary(s) for s in release])
def ba(p):return float((p[y].mean()+(~p[~y]).mean())/2)
o=pred.copy();o[active]=y[active]
n=[int((~y).sum()),int(y.sum())]
b=ba(pred)
print(json.dumps(dict(n=n,n_events=int(active.sum()),target=b,ceiling=ba(o),count_only_ceiling=min(1.,b+int(active.sum())/(2*min(n))),wrong_by_label=[int((active&(~y)&pred).sum()),int((active&y&(~pred)).sum())],active_by_label=[int((active&(~y)).sum()),int((active&y).sum())])))

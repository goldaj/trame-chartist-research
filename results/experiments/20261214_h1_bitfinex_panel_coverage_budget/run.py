from math import ceil
from pathlib import Path
import hashlib,json,sys
import numpy as np
p=Path(sys.argv[1])
assert hashlib.sha256(p.read_bytes()).hexdigest()=="ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546"
with np.load(p,allow_pickle=False) as d:
 t=d["t"].ravel();y=d["y"].ravel().astype(bool);cut=(d["cut"]>d["prior"]).ravel()
assert t.size==43800 and np.all(t%3600==0) and t.max()<1640995200 and np.all(np.diff(t)>0)
N=[int((~y).sum()),int(y.sum())]
b=float((cut[y].mean()+(~cut[~y]).mean())/2)
w=.5/min(N)
r=(.60-b)/w
print(json.dumps(dict(n_class=N, baseline=b, upper_276=b+276*w, upper_432=b+432*w,perfect=ceil(r),sensitivity_20pct=ceil(r/.2),sensitivity_10pct=ceil(r/.1)),indent=2))

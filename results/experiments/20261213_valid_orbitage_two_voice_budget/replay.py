from pathlib import Path
import hashlib, json, sys
import numpy as np
from fractions import Fraction as F

def load(p,h):
    assert hashlib.sha256(Path(p).read_bytes()).hexdigest()==h
    return np.load(p,allow_pickle=False)
with load(sys.argv[1],"206a531c642cb98cd17496634966f3abfa98bca1c381439f7274bb585995a81b") as a, load(sys.argv[2],"2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383") as b:
    t,y,p=(a[k] for k in ("t","y","prior"))
    assert (t.size,np.diff(t).min(),np.diff(t).max())==(1826,86400,86400)
    assert t.max()<int(np.datetime64("2022","s").astype(int))
    for k,j in (("t","t"),("y","y"),("prior","prior"),("base","additive")):
        np.testing.assert_array_equal(a[k],b[j])
    s,l,twin,raw,guard=(a[k]>=p for k in ("short","long","base","raw","cross"))
    n=[int(sum(y==c)) for c in (0,1)]
    def counts(m):return [int(sum(m&(y==c))) for c in (0,1)]
    def score(correct):return float(sum(F(z,2*v) for z,v in zip(counts(correct),n)))
    sc,lc,bc=s==y,l==y,twin==y
    assert sum(raw!=s)==4 and np.all((raw==s)|(raw==l))
    print(json.dumps(dict(n=n,twin=score(bc),short=score(sc),long=score(lc),raw=score(raw==y),guard=score(guard==y),
      headroom_two=score(sc|lc),headroom_with_twin=score(sc|lc|bc),disagree=int(sum(s!=l)),
      long_repairs=counts(~sc&lc),long_harms=counts(sc&~lc),route_repairs=counts(~sc&(raw==y)),route_harms=counts(sc&(raw!=y))),sort_keys=True))

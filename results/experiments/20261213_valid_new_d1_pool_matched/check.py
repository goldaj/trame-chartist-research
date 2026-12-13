import contextlib, io,json,runpy,sys
from itertools import combinations
import numpy as np
from pathlib import Path
from hashlib import sha256
SPECS=(("age","age",.5385950240687174),("round","round",.5424125917585911),("homometric-pool","triplet",.5335085540788904),("lyndon","real",.5347828867738506))
PINS={"age":"69d31897a16850fe098737c98ba76abc1a58ac4992da55805e1bd54ea35b3086",
"round":"37ab165a93e899df469973dc781b9766ba088684dfff5b7bcceb84a737bdea81",
"homometric-pool":"213af349595080cbe0751442f2d180b711166182207aee03d66083ddeb834fe5",
"lyndon":"c8811fa9575a1f92e6da7b3e0d6ae2f46305935a5b2f3fd05f3bf16ffbf11da2"}
decisions=[]
for file,key,score in SPECS:
    x=Path(sys.argv[1])/f"trame-d1-{file}.py"
    assert sha256(x.read_bytes()).hexdigest()==PINS[file]
    with contextlib.redirect_stdout(io.StringIO()) as s:
        v=runpy.run_path(str(x))
    j=json.loads(s.getvalue().splitlines()[-1])
    assert abs(j["scores"][key]["ba"]-score)<1e-12
    snap=tuple(v[a] for a in ("t","y","p","q"))
    if decisions: assert all(np.array_equal(a,b) for a,b in zip(snap,ref))
    ref=snap
    decisions.append(v["pred"][key]>v["p"])
    print(file,sha256(x.read_bytes()).hexdigest())
t,y,p,q=ref; y=y.astype(bool);base=q>p; right=base==y
w=np.where(y,.5/y.sum(),.5/(~y).sum())
m=np.column_stack(decisions)!=base[:,None]
unique =len({r.tobytes() for r in decisions})
u=m.any(1); two=m.sum(1)>=2
ba=lambda x:float(w[x].sum())
oracle=ba(right|u)
actualtwo=ba(right^two)
mo=t.astype("datetime64[s]").astype("datetime64[M]").astype(int)
chunks=[np.flatnonzero((mo*2+base)==s) for s in np.unique(mo*2+base)]
rng=np.random.default_rng(20261207)
draws=np.zeros(2000)
for k in chunks:
    ww=w[k]*(~right[k])
    local=u[k]
    r=np.array([ww@np.roll(local,j) for j in range(len(k))])
    draws+=r[rng.integers(len(k),size=len(draws))]
base_score=ba(right)
draws+=base_score
print(json.dumps(dict(n=len(t),base=base_score,unique=unique,
  counts=m.sum(0).tolist(), repairs=((~right)[:,None]&m).sum(0).tolist(),
  overlap=[int((m[:,i]&m[:,j]).sum()) for i,j in combinations(range(4),2)],
  union=int(u.sum()), union_repairs=int((u&~right).sum()),
  oracle=oracle,null_mean=float(draws.mean()),null_ci=np.quantile(draws,[.025,.975]).tolist(),at_least=int((draws>=oracle-1e-12).sum()),two=int(two.sum()),two_score=actualtwo)))

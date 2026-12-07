"""Measure complementary directions without learning from past observations."""
import argparse,json,math
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.multigate_d1 import ARMS,metric
PROTOCOL="cae6e78548d6de5f95745c63db8096a1ebd7a369"
CANDIDATES=(261,262,264,265,266,267,268)

def run(out):
    s={}
    pins={}
    def read(i,names):
        p=Path(f"daily{i}/private_predictions.npz")
        pins[str(i)]=sha256(p.read_bytes()).hexdigest()
        with np.load(p,allow_pickle=False) as f:
            if not s: s.update({k:f[k] for k in ("t","y","prior","base")})
            for k,v in s.items(): np.testing.assert_array_equal(v,f[k])
            return [f[k]>s["prior"] for k in names]
    x=np.array([v for i,names in ARMS.items() for v in read(i,names)])
    p={i:read(i,("cross",))[0] for i in CANDIDATES}
    t,y,prior,b=(s[k] for k in ("t","y","prior","base"))
    assert len(t)==1826 and t.max()<tr.END
    b=b>prior
    npos=int(y.sum());nneg=len(y)-npos
    miss=(b!=y)&(x!=y[None,:]).all(0)
    base=metric(y,b,x)
    def breakdown(mask):
        return [int((mask&y).sum()),int((mask&~y).sum())]
    candidates={}
    for i,c in p.items():
        candidates[str(i)]=dict(new_corrections=breakdown(miss&(c==y)),hurt_twin=breakdown((b==y)&(c!=y)),
            ba=float(tr.ba(tr.confusion(y,c,.5).sum(0))))
    union=np.array(list(p.values()))
    reserve=breakdown(miss&(union==y[None,:]).any(0))
    more=metric(y,b,np.r_[x,union])
    step=.5/min(npos,nneg)
    gap=lambda q:max(0,math.ceil((.7-q)/step))
    data=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      prior_files_sha256=pins,class_sizes=[npos,nneg],shared_misses=breakdown(miss),extra_solved_union=reserve,
      before=base,after=more,min_more_if_favorable_before=gap(base["oracle"]),min_more_if_favorable_after=gap(more["oracle"]),
      candidates=candidates,trained=False)
    assert abs(more["oracle"]-base["oracle"]-.5*(reserve[0]/npos+reserve[1]/nneg))<1e-12
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(data,sort_keys=True,indent=2)+"\n")
    print(json.dumps({k:data[k] for k in ("shared_misses","extra_solved_union","min_more_if_favorable_before","min_more_if_favorable_after","candidates","after")}))
if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--out",type=Path,required=True)
    a=p.parse_args()
    run(a.out)

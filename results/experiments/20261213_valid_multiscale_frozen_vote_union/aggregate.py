"""Load the immutable experiment script; insert only aggregate counters."""
import hashlib,math,sys
from pathlib import Path
src=Path(sys.argv[1]).read_text()
assert hashlib.sha256(src.encode()).hexdigest()==sys.argv[2]
g=sys.argv[3]
expected=([114,127,126],[137,150,150]) if g=="h1" else ([2,2,4],[7,7,10])
assert g in ("h1","d1")
before='    for k,X in zip(("levels","timing","fracture"),xs):'
body='        diff=repair.astype(int)-harm.astype(int)'
finish='    print(json.dumps(out,indent=2))\nif __name__=="__main__":'
for s in (before,body,finish):assert src.count(s)==1
src=src.replace(before,"    Repairs=[]\n"+before).replace(body,"        Repairs.append(repair.copy())\n"+body)
src=src.replace(finish,"\n    assert [a[\"repair\"] for a in out[\"arms\"].values()]==expected[0]\n    assert [a[\"harm\"] for a in out[\"arms\"].values()]==expected[1]\n    count=np.stack(Repairs).sum(axis=0)\n    weights=.5/np.bincount(y.astype(int))[y.astype(int)]\n    best=float(weights.max())\n    a=ba(C)\n    exact=a+float(weights[count>0].sum())\n    counts=np.bincount(count,minlength=4)\n    weak=a+int(count.sum())*best\n    out[\"oracle_votes\"]=dict(multiplicity=counts.tolist(),repairs_union=int(sum(count>0)),intersection=int(sum(count==3)),\n        ceiling_exact=exact,ceiling_disjoint=weak,\n        minimum_more_distinct=max(0,math.ceil((.60-exact)/best-1e-12)),\n        minimum_more_disjoint=max(0,math.ceil((.60-weak)/best-1e-12)),\n        class_count=np.bincount(y.astype(int)).tolist())\n"+finish)
sys.argv=[sys.argv[1]]+sys.argv[4:]
exec(compile(src,"aggregate_only.py","exec"),dict(__name__="__main__",expected=expected,math=math))

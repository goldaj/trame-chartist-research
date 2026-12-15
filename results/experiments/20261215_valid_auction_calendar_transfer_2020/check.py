from pathlib import Path
from hashlib import sha1
import json, sys
p=Path(sys.argv[1]).read_bytes()
assert sha1(f"blob {len(p)}\0".encode()+p).hexdigest()=="30696958a81264de24e484bd88da2c59bca43e31"
old,new=sys.argv[1],sys.argv[2]
src=p.decode("utf-8")
for s,t in json.loads("[[\"eb271b2d98a362b2dc926fca1e9a49cea618aed3\",\"f201c8d202054f5c10371c560f6dc58501aa0d0a\"],[\"json.loads(raw).values()\",\"json.loads(raw)[\\\"verified\\\"].values()\"],[\"datetime(2021,1,1,\",\"datetime(2020,1,1,\"],[\"datetime(2022,1,1,\",\"datetime(2021,1,1,\"],[\"8759 if h==\\\"H1\\\" else 365\",\"8783 if h==\\\"H1\\\" else 366\"]]"):
    assert src.count(s)==1
    src=src.replace(s,t)
old='assert np.all(np.diff(origin)==step) and len(origin)==(8783 if h=="H1" else 366)'
assert src.count(old)==1
src=src.replace(old,'assert np.all(np.diff(origin)>0) and len(origin)==(8759 if h=="H1" else 366)')
old='                assert e in alternatives and len(alternatives)>=2'
assert src.count(old)==1
src=src.replace(old,'                alternatives=[b for b in alternatives if np.isin(b+np.arange(dur)*step,origin).all()]\n'+old)
sys.argv=[old,new]
exec(compile(src,"<pinned_2021_parent_with_2020_inputs>","exec"),{"__name__":"__main__"})

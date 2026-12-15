from pathlib import Path
from hashlib import sha1
import sys
p=Path(sys.argv.pop(1)).read_bytes()
assert sha1(f"blob {len(p)}\0".encode()+p).hexdigest()=="e4ca3cb400ac8585193fff8afe9e5c64049cef90"
src=p.decode("utf-8")
for a,b in (
 ("t0-180*D","t0-30*D"),
 ('["load_all"]("D1",c,a)','["load_all"]("H1",c,a)'),
 ("h==D and np.all(t%D==0)","h==3600 and np.all(t%h==0)"),
 ('F["intervals"]','F["recurrence"]'),
 ('big=np.abs(np.expm1(np.where(y,amp,-amp)))>.01','abs_r=np.abs(np.expm1(np.where(y,amp,-amp)))\n threshold=np.quantile(abs_r[initial],2/3)\n big=abs_r>threshold'),
 ('"train_n":int(initial.sum())','"train_n":int(initial.sum()),"threshold":float(threshold)'),
 ('"twin"','"cut"')
):
 assert src.count(a)>0
 src=src.replace(a,b)
exec(compile(src,"<pinned_D1_parent_with_H1_inputs>","exec"),{"__name__":"__main__"})

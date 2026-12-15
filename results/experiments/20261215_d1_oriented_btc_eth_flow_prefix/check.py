from pathlib import Path
from hashlib import sha1
import sys
p=Path(sys.argv.pop(1)).read_bytes()
assert sha1(f"blob {len(p)}\0".encode()+p).hexdigest()=="fa18deb89eb51bde3da36e481727f32dee2b19a1"
src=p.decode("utf-8")
for a,b in (
 ("exotic54/private_predictions.npz","daily39/private_predictions.npz"),
 ('B["PINS"]["H1"]','B["PINS"]["D1"]'),
 ('("t","y","cut","prior")','("t","y","additive","prior")'),
 ("origin=ts-H","origin=ts-24*H\n assert np.all(ts%(24*H)==0) and np.all(np.diff(ts)==24*H)"),
 ("np.arange(12,0,-1)","np.arange(48,0,-1)"),
 ("steps-24*H","steps-48*H"),
 ('"cut"','"twin"')
):
 assert src.count(a)>0
 src=src.replace(a,b)
exec(compile(src,"<pinned_H1_parent_with_D1_inputs>","exec"),{"__name__":"__main__"})

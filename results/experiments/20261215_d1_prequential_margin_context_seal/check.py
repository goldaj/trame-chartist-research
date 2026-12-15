from pathlib import Path
from hashlib import sha1
import json,sys
p=Path(sys.argv[1]).read_bytes()
assert sha1(f"blob {len(p)}\0".encode()+p).hexdigest()=="b131861e2fe1e6255218dd94e78236c84ab96203"
src=p.decode("utf-8")
for a,b in (
 ("H=3600;D=24*H","H=86400;D=H"),
 ("ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546","2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383"),
 ("exotic54/private_predictions.npz","daily39/private_predictions.npz"),
 ('"t","y","cut","prior"','"t","y","additive","prior"'),
 ("assert np.all(np.diff(t)>0)","assert np.all(np.diff(t)==H) and np.all(t%H==0)"),
 ("valid,t,label,96","valid,t,label,4"),
 (",a,96",",a,4")
):
 assert src.count(a)>0
 src=src.replace(a,b)
src=src.replace('"cut"','"twin"')
exec(compile(src,"<pinned_H1_parent_with_D1_inputs>","exec"),{"__name__":"__main__"})

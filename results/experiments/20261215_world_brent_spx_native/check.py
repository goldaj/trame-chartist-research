import sys,hashlib
from pathlib import Path
src=Path(sys.argv.pop(1));raw=src.read_bytes()
assert hashlib.sha256(raw).hexdigest()=='dbb5370d2b1bfa98e952c65f8d81317e5605b88c6b5921b53c3b1fd18df73a1e'
s=raw.decode()
s=s.replace("exec(compile(prefix,str(src),'exec'))","assert 'K=np.array' in prefix; prefix=prefix.replace('K=np.array','S,B=B,S\\nK=np.array',1); exec(compile(prefix,str(src),'exec'))").replace('lagged_spx','lagged_brent').replace("('lag_b',","('lag_spx',")
exec(compile(s,str(src),'exec'))

import sys,hashlib
from pathlib import Path
src=Path(sys.argv.pop(1));raw=src.read_bytes()
assert hashlib.sha256(raw).hexdigest() in ('f1fad28daa6b609b62df39e62977d2408bcb774469eb0b71232ee226000ad8bf','defa283c4f879cf92ccc015de757e00397722739556727e2d417c7bb86a7b6e9')
s=raw.decode()
old='np.unique((o[m]+3*24*H)//(7*24*H),return_inverse=True)'
new='np.unique(o[m].astype("datetime64[s]").astype("datetime64[M]"),return_inverse=True)'
target="exec(compile(a,sys.argv[3],'exec'))"
P='assert '+repr(old)+' in a; a=a.replace('+repr(old)+','+repr(new)+'); '+target
needle="exec(compile(s,str(src),'exec'))"
assert s.count(needle)==1
s=s.replace(needle,"assert "+repr(target)+" in s; s=s.replace("+repr(target)+","+repr(P)+"); "+needle)
exec(compile(s,str(src),'exec'))

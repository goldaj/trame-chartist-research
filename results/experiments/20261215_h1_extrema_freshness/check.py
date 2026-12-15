import sys,hashlib
from pathlib import Path
src=Path(sys.argv.pop(1))
raw=src.read_bytes()
assert hashlib.sha256(raw).hexdigest()=="6fac7eb46fede50a718112f592cdcff4311d2e35a17e8e267a99356e6d1e9dfc"
s=raw.decode()
for x,y in [
 ("range(t-H-35*300,t-H+1,300)","range(t-35*300,t+1,300)"),
 ("keys[-1]==t-H","keys[-1]==t"),
 ("t0=36*300+H","t0=36*300"),
 ("{**z,t0:(120,121,99,110)}","{**z,t0+300:(120,121,99,110)}")]:
    assert x in s
    s=s.replace(x,y)
exec(compile(s,str(src),'exec'))

import sys,hashlib
from pathlib import Path
src=Path(sys.argv.pop(1));raw=src.read_bytes()
assert hashlib.sha256(raw).hexdigest()=='e0c5de50bd08e49948732bc8ac52a17983b1f69d388e9e20ea8bccb5faeaa172'
s=raw.decode()
s=s.replace("exec(compile(raw.decode().split('\\nO={',1)[0],str(src),'exec'))","import contextlib,io\nwith contextlib.redirect_stdout(io.StringIO()):\n    exec(compile(raw.decode(),str(src),'exec'))")
s=s.replace('if n==\'BTC\':continue','if n.startswith(\'BTC\'):continue').replace('fit(list(datasets),','fit([n for n in datasets if n!="BTC_D1"],').replace('twin=float(w@B)','cut=float(w@B)')
s=s.replace('b9a9d957a3b41140d24de160912fe93012defa2c005cb0753eebab1a9bbb6234','b9a9d957a3b41140d24de160912fe93012defa2c005cb0753eebab1a9bbb6234')
assert "contextlib" in s and "startswith" in s and "if n!=\"BTC_D1\"" in s
# Check the wrapper being replayed exactly, not the now different D1 wrapper.
i=s.index("assert hashlib.sha256(raw).hexdigest()==");j=s.index("\n",i)
s=s[:i]+"assert hashlib.sha256(raw).hexdigest()=="+repr('a75f06585693f51233bd719b2d6b14f95c4ba0e4bf9f83a23c80bb1b7d6d202e')+s[j:]
exec(compile(s,str(src),'exec'))

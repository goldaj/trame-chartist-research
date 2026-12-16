from hashlib import sha1
from pathlib import Path
import sys
a=Path(sys.argv.pop(1)).read_bytes()
assert sha1(f"blob {len(a)}\0".encode()+a).hexdigest()=="2a4fb059d9cf8ffb30c70e41739b26f170a68d22"
s=a.decode()
pre='s=p.decode()'
s=s.replace(pre,pre+'''
s=s.replace(" initial=tr&avail"," test=(t>=ep('2018-01-01'))&(t<ep('2020-01-01'))\\n initial=(t<ep('2018-01-01')-20*D)&avail")
''')
s=s.replace("for year in (2020,2021):","for year in (2018,2019):")
assert "for year in (2018,2019):" in s and "test=(t>=ep" in s
exec(compile(s,"<pinned_ordinal_subsequence>","exec"),{"__name__":"__main__"})

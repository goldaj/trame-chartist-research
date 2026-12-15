import sys,hashlib
from pathlib import Path
src=Path(sys.argv.pop(1));raw=src.read_bytes()
assert hashlib.sha256(raw).hexdigest()=='75b6373b4e8f0474b5e13ec9d122930592bfe8b774ab3b3dd8ff37fbe1e66222'
s=raw.decode()
s=s.replace("exec(compile(s,str(src),'exec'))", """
s=s.replace('ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546','2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383').replace('o=t-3600','o=t-D').replace("j['cut']","j['additive']").replace('o%3600==0','o%D==0').replace('tr.sum()>16500','tr.sum()>690').replace("'CUT':base","'TWIN':base")
assert 'o=t-D' in s and 'o%D==0' in s
exec(compile(s,str(src),'exec'))
""")
exec(compile(s,str(src),'exec'))

import sys,hashlib
from pathlib import Path
src=Path(sys.argv.pop(1));raw=src.read_bytes()
assert hashlib.sha256(raw).hexdigest()=='ae1b884ad556b4f966349edb8927504e64dea0d0324b82c2c5b0767cb14215a1'
s=raw.decode()
s=s.replace('range(t-24*H,t,H)','range(t-23*H,t+H,H)').replace('keys[-1]==t-H','keys[-1]==t').replace('token(25*H','token(24*H')
s=s.replace("exec(compile(a,str(src),'exec'))", """
a=a.replace('ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546','2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383').replace('o=t-H','o=t-24*H').replace("j['cut']","j['additive']").replace('len(t)==43800','len(t)==1826').replace('o%H==0','o%(24*H)==0').replace("'CUT':base","'TWIN':base")
assert 'o=t-24*H' in a and "o%(24*H)==0" in a
exec(compile(a,str(src),'exec'))
""")
exec(compile(s,str(src),'exec'))

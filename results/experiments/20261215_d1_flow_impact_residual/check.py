import sys,hashlib
from pathlib import Path
src=Path(sys.argv.pop(1));raw=src.read_bytes()
assert hashlib.sha256(raw).hexdigest()=='df129dbbfe486e882a243fc90f4f292680d23244e31f08b32a1193ddfceaae39'
s=raw.decode()
s=s.replace("exec(compile(s,str(src),'exec'))", """
s=s.replace('range(t-48*H,t,H)','range(t-47*H,t+H,H)').replace('keys[-1]==t-H','keys[-1]==t').replace('token(49*H','token(48*H')
target="exec(compile(a,str(src),'exec'))"
edits=[
('ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546','2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383'),
('o=t-H','o=t-24*H'),("j['cut']","j['additive']"),('len(t)==43800','len(t)==1826'),('o%H==0','o%(24*H)==0'),("'CUT':base","'TWIN':base")]
assert target in s
s=s.replace(target,"for x,z in "+repr(edits)+": a=a.replace(x,z)\\n"+target)
exec(compile(s,str(src),'exec'))
""")
exec(compile(s,str(src),'exec'))

from pathlib import Path
import hashlib,sys
source=Path(sys.argv.pop(1));raw=source.read_bytes()
assert hashlib.sha256(raw).hexdigest()=='fb6ff8a4de176ae1ff5b3d6759b48d19e50a6d2684e916aee958e08f8ea1440b'
s=raw.decode().replace('2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383','ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546').replace('o=t-D','o=t-3600').replace("j['additive']","j['cut']").replace('o%D==0','o%3600==0').replace("'TWIN':base","'CUT':base").replace('assert tr.sum()>650','assert tr.sum()>17000').replace('t=o-7*D','t=(o//D)*D-7*D')
assert 'o=t-3600' in s and 't=(o//D)*D-7*D' in s
exec(compile(s,str(source),'exec'))

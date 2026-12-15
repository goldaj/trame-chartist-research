import sys,hashlib,ast
from pathlib import Path
src=Path(sys.argv.pop(1));rf=Path(sys.argv.pop(1))
raw=src.read_bytes();r=rf.read_bytes()
assert hashlib.sha256(raw).hexdigest()=='9160e8f12574acbe9897bea57b26c986c26f386c57c146db056c8ed186820579' and hashlib.sha256(r).hexdigest()=='15fe30bc037e9a09db3f379103de1b19c8603ce95c335f5699ef7196572487a9'
RFF=next(ast.literal_eval(n.value) for n in ast.parse(r.decode()).body if isinstance(n,ast.Assign) and any(isinstance(v,ast.Name) and v.id=='RFF' for v in n.targets))
s=raw.decode();i=s.index("a=a[a.index")
prefix=s[:i].replace('range(t-72*H,t,H)','range(t-71*H,t+H,H)').replace('keys[-1]==t-H','keys[-1]==t').replace('token(73*H','token(72*H')
exec(compile(prefix,str(src),'exec'))
a=a[a.index('\nb,pins=read()'):]
a=a.replace('ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546','2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383').replace('o=t-H','o=t-24*H').replace("j['cut']","j['additive']").replace('len(t)==43800','len(t)==1826').replace('o%H==0','o%(24*H)==0').replace("'CUT':base","'TWIN':base").replace('np.zeros(10)','np.zeros(62)')
i=a.index('for k,i in');j=a.index("out={'n_train'")
a=a[:i]+RFF+a[j:];a=a.replace('np.unique((o[m]+3*24*H)//(7*24*H),return_inverse=True)','np.unique(o[m].astype("datetime64[s]").astype("datetime64[M]"),return_inverse=True)').replace("'source_pins':pins","'source_pins':pins,'fit_cpu_s':fit_seconds")
assert 'o=t-24*H' in a and "o%(24*H)==0" in a
exec(compile(a,str(src),'exec'))

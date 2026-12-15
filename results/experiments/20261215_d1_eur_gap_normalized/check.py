import sys,hashlib
from pathlib import Path
src=Path(sys.argv.pop(1));raw=src.read_bytes()
assert hashlib.sha256(raw).hexdigest()=='bd6d21a563e745e4110fe9657309d1070f6a31ac4ba20a2c700193ffe2bc0de0'
s=raw.decode()
s=s.replace("p=s[s.index", "p=s[s.index",1)
s=s.replace("exec(compile(p,str(src),'exec'))", """
p=p.replace('np.zeros(14)','np.zeros(22)').replace('X[tr,:13]','X[tr,:21]').replace('X[:,:13]','X[:,:21]').replace('W[:,9:11]!=W[:,11:13]','W[:,9:13]!=W[:,17:21]')
p=p.replace("('fx',range(5)),('bag',range(9)),('word',range(11)),('matched',[*range(9),11,12])","('raw',range(9)),('sqrt',[0,*range(5,13)]),('linear',[0,*range(5,9),*range(13,17)]),('permuted',[0,*range(5,9),*range(17,21)])")
exec(compile(p,str(src),'exec'))
""")
s=s.replace("np.r_[(t-d)/D,R,word(R,G),d]","np.r_[(t-d)/D,R,G,R/np.sqrt(G),R/G,R/np.sqrt(np.roll(G,1)),d]")
assert "R/np.sqrt(G)" in s
exec(compile(s,str(src),'exec'))

import sys,hashlib
from pathlib import Path
w=Path(sys.argv.pop(1));p0=Path(sys.argv.pop(1));h=w.read_bytes();raw=p0.read_bytes()
assert hashlib.sha256(h).hexdigest()=='dbb5370d2b1bfa98e952c65f8d81317e5605b88c6b5921b53c3b1fd18df73a1e'
assert hashlib.sha256(raw).hexdigest()=='75b6373b4e8f0474b5e13ec9d122930592bfe8b774ab3b3dd8ff37fbe1e66222'
s=raw.decode().replace("exec(compile(s,str(src),'exec'))","exec(compile(s.split('\\nf=Path(sys.argv[3])',1)[0],str(src),'exec'))")
exec(compile(s,str(p0),'exec'))
q=h.decode();q=q[q.index('d=np.array(sorted(S))'):]
q=q.replace('sorted(S)','sorted(B)').replace('[S[i] for i in d]','[B[i] for i in d]').replace('t<1577836800','t<1546300800').replace('tr.sum()>680','tr.sum()>900').replace('for yr in (2020,2021):','for yr in (2019,2020):').replace("('lagged_spx',[0,1,3,5])","('lagged_eur',[0,2,4,6])").replace("A['lagged_spx']","A['lagged_eur']")
exec(compile(q,str(w),'exec'))

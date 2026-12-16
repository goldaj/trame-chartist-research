from pathlib import Path
from hashlib import sha1
from contextlib import redirect_stdout
from io import StringIO
import json,sys,numpy as np
volume,analog,parent,base,bounds=sys.argv[1:]
cache={}
def emit(key,t,y,p,thr,q,avail):cache[key]=tuple(np.array(z) for z in (t,y,p,thr,q,avail))
def replay(path,sha,which):
 b=Path(path).read_bytes()
 assert sha1(f"blob {len(b)}\0".encode()+b).hexdigest()==sha
 s=b.decode()
 mark=" out={}\n for year"
 assert s.count(mark)==1
 s=s.replace(mark,f" capture({which!r},t,y,p,thr,pred[{which!r}],avail)\n"+mark)
 s=s.replace('{"__name__":"__main__",','{"capture":capture,"__name__":"__main__",')
 if '"capture":capture' not in s:s=s.replace('{"__name__":"__main__"}','{"capture":capture,"__name__":"__main__"}')
 old=sys.argv
 try:
  with redirect_stdout(StringIO()):
   sys.argv=[path,parent,base];exec(compile(s,"<pinned_expert>","exec"),{"__name__":"__main__","capture":emit})
 finally:sys.argv=old
replay(volume,"90df3bc27f45462e56e8335a67f00647e1ffb83f","concentration")
replay(analog,"3e703949eca4ddba9dc20a36bb40f0c026613cf3","analog")
t,y,p,th,a,v=cache["concentration"];t1,y1,p1,th1,b,v1=cache["analog"]
for q,r in ((t,t1),(y,y1),(p,p1),(th,th1)):np.testing.assert_equal(q,r)
B=json.loads(Path(bounds).read_text());result={}
for year,metrics in B.items():
 ep=lambda s:int(np.datetime64(s,'s').astype('int64'))
 sel=(t>=ep(f"{year}-01-01"))&(t<ep(f"{int(year)+1}-01-01"))
 yy=y[sel]; ca,cb=(a[sel]>th[sel]),(b[sel]>th[sel]);ref=p[sel]>th[sel]
 A=ca!=ref;C=cb!=ref;wrong=ref!=yy
 assert int(sel.sum())==metrics["n"] and v[sel].all() and v1[sel].all()
 assert int((A&wrong).sum())==metrics["volume_repairs"] and int((C&wrong).sum())==metrics["analog_repairs"]
 ba=lambda c:50*float(c[yy].mean()+c[~yy].mean())
 stats=lambda m:dict(repair=int((m&wrong).sum()),harm=int((m&~wrong).sum()))
 bands={"volume_only":stats(A&~C),"analog_only":stats(C&~A),"both":stats(A&C)}
 oracle=ba(~wrong|A|C)
 assert metrics["oracle_BA_outer"][0]-1e-8<=oracle<=metrics["oracle_BA_outer"][1]+1e-8
 result[year]=dict(bands=bands,cut=ba(~wrong),consensus=ba((ref^(A&C))==yy),oracle=oracle,
    vote_all_disagreements=ba((ref^(A|C))==yy),oracle_volume=ba(~wrong|A),oracle_analog=ba(~wrong|C))
print(json.dumps(result,indent=2))

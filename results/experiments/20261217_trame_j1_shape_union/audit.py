"""Matched historical oracle diagnostic. Never emit private per-origin outcomes."""
import contextlib, hashlib, io, json, sys
from pathlib import Path
import numpy as np

PINS={
'intraday_path_efficiency': ('eb2a469676b2fffe801ba751558af6beebda6ddf2bd79947ba0862f03b20b0a4', .55642),
'ordered_excursion': ('ef3938b48f8c95fbd5130f850378895bd7606bbd1064249b72f712615630dd55', .56092),
'volume_translation': ('16d953caa453193b8f7c408f499dfd2c06e417f37b423c3e41ff20dd3fa9c4e9', .49719),
'record_word': ('1f1b6e4d8c12903840e86548a9e8dd8bf0a14a1f9fc15d5a30d8b7aa8053cfb8', .52311),
}
files, corpus = map(Path, sys.argv[1:3])
saved=list(sys.argv)
def ba(q,y):return float((q[y].mean()+(~q[~y]).mean())/2)
data={}
for name,(pin,expected) in PINS.items():
 f=files/(name+'.py'); code=f.read_bytes()
 assert hashlib.sha256(code).hexdigest()==pin
 source=code.decode()
 assert source.count('primary=summar(')==1
 def capture(forecast,prediction):
  ns['captured']=prediction.copy()
  return forecast(prediction)
 ns={'capture_primary':capture,'__name__':'__main__'}
 sys.argv=[str(f),str(corpus)]
 with contextlib.redirect_stdout(io.StringIO()) as buffer:
  exec(compile(source.replace('primary=summar(', 'primary=capture_primary(summar,'),str(f),'exec'),ns)
 sys.argv=saved
 out=json.loads(buffer.getvalue())
 assert abs(out['primary']['ba']-expected)<.000006 and abs(out['ref']-.55838)<.000006, (name,out)
 o,y,p,q=[ns[k] for k in ('ot','yt','pt','captured')]
 assert len(o)==len(set(o)) and (o>=1609459200).all() and (o+86400<1640995200).all()
 data[name]={int(t):(bool(yy),bool(pp),bool(qq)) for t,yy,pp,qq in zip(o,y,p,q)}
origins=sorted(set.intersection(*(set(d) for d in data.values())))
assert len(origins)>=300
arms=[]
for name,rows in data.items():
 a=np.array([rows[i] for i in origins],dtype=bool)
 if not arms: y,p=a[:,0],a[:,1]
 else: assert np.array_equal(a[:,0],y) and np.array_equal(a[:,1],p)
 q=a[:,2]
 arms.append((name,(q==y)&(p!=y),(q!=y)&(p==y),ba(q,y)))
M=np.stack([m for _,m,_,_ in arms])
H=np.stack([h for _,_,h,_ in arms]); U=M.any(axis=0)
print(json.dumps(dict(n=len(origins),classes=[int((~y).sum()),int(y.sum())],
 reference=ba(p,y), oracle=ba(p^U,y), repair_union=[int((U&~y).sum()),int((U&y).sum())],
 harm_union=[int((H.any(axis=0)&~y).sum()),int((H.any(axis=0)&y).sum())],
 pairs=M.astype(int)@M.astype(int).T,
 arms=[dict(name=name,ba=score,repairs=int(m.sum()),exclusive=int((m&(M.sum(axis=0)==1)).sum()),
 harms=int(h.sum()),repairs_class=[int((m&~y).sum()),int((m&y).sum())],
 harms_class=[int((h&~y).sum()),int((h&y).sum())]) for name,m,h,score in arms]
 ),default=lambda a:a.tolist()))

"""Pinned adapter for one exploratory hourly two-vote transfer, no case outputs."""
import contextlib,hashlib,io,json,sys
from pathlib import Path
import numpy as np
pins={
'first_exit': ('fec138a6cde1cfd48bf479059cdc01f3868862a0717c9130520f523be7a5a7be',.53854),
'volume_alignment': ('0542d8fbc750d1cfe5f3f23eaee435b8d81083be26327f2da0adc36f301839aa',.53699),
'concentration': ('9001dafc3badc58fb46c1755965e0a6b7dfe4b028e5f6990e3ac6437b96f4c69',.53813),
'quarter_order': ('6957a55093fc2187aae9e5e58759efcadc862cc2daa926dbff243854091d54a3',.53567),
}
files,corpus=map(Path,sys.argv[1:3])
saved=list(sys.argv)
data={}
for name,(pin,expected) in pins.items():
 p=files/(name+'.py');raw=p.read_bytes()
 assert hashlib.sha256(raw).hexdigest()==pin
 source=raw.decode()
 field='ordered' if name=='quarter_order' else 'primary'
 start=field+'=summar('
 assert source.count(start)==1
 def capture(forecast,prediction):
  ns['captured']=prediction.copy()
  return forecast(prediction)
 ns={'capture_primary':capture,'__name__':'__main__'}
 sys.argv=[str(p),str(corpus)]
 with contextlib.redirect_stdout(io.StringIO()) as buffer:
  exec(compile(source.replace(start,field+'=capture_primary(summar,'),str(p),'exec'),ns)
 sys.argv=saved
 out=json.loads(buffer.getvalue())
 assert abs(out[field]['ba']-expected)<.00001,(name,out[field]['ba'])
 o,y,b,q=[ns[k] for k in ('ot','yt','bt' if name=='quarter_order' else 'pt','captured')]
 assert len(o)==len(set(o)) and (o>=1609459200).all() and (o+3600<1640995200).all()
 data[name]={int(t):(bool(yy),bool(bb),bool(qq)) for t,yy,bb,qq in zip(o,y,b,q)}
origins=sorted(set.intersection(*(set(d) for d in data.values())))
assert len(origins)>=8000
ot=np.asarray(origins,dtype=np.int64)
A=[]
for name,rows in data.items():
 a=np.array([rows[i] for i in origins],dtype=bool)
 if not A:y,p=a[:,0],a[:,1]
 else:assert np.array_equal(a[:,0],y) and np.array_equal(a[:,1],p)
 A.append(a[:,2])
V=np.stack(A)!=p
f=V.sum(axis=0)>=2
q=p^f
U=V.any(axis=0)
oracle=p^(U&(p!=y))
def ba(q,a):return float((q[a].mean()+(~q[~a]).mean())/2)
half=ot<1625097600
rng=np.random.default_rng(20261217)
blocks=[[np.flatnonzero(h&(ot//604800==j)) for j in np.unique((ot//604800)[h])] for h in (half,~half)]
draws=[]
for _ in range(1000):
 ii=np.concatenate([g[j] for g in blocks for j in rng.integers(0,len(g),len(g))])
 if y[ii].any() and (~y[ii]).any():draws.append(ii)
rng=np.random.default_rng(20261217)
strata=[(np.flatnonzero(h&(p==s)&U),int((h&(p==s)&f).sum())) for h in (half,~half) for s in (False,True)]
blind=[]
for _ in range(500):
 ff=np.zeros(len(y),bool)
 for ix,k in strata: ff[rng.choice(ix,k,replace=False)]=True
 blind.append(ba(p^ff,y))
print(json.dumps(dict(n=len(ot),unmatched=[len(rows)-len(ot) for rows in data.values()],base=ba(p,y),eligible=int(U.sum()),flips=int(f.sum()),score=ba(q,y),repairs=int((f&(p!=y)).sum()),harms=int((f&(p==y)).sum()),delta=ba(q,y)-ba(p,y),ci=np.quantile([ba(q[i],y[i])-ba(p[i],y[i]) for i in draws],[.025,.975]).tolist(),halves=[ba(q[h],y[h])-ba(p[h],y[h]) for h in (half,~half)],blind_mean=float(np.mean(blind)),blind_not_worse=float(np.mean(np.array(blind)>=ba(q,y))),oracle=ba(oracle,y),oracle_repairs=int((U&(p!=y)).sum()),oracle_harms=int((U&(p==y)).sum()))))

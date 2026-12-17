"""Frozen vote-state gates; Python 3 and NumPy, no new price input."""
import hashlib,json,sys
from pathlib import Path
import numpy as np
root=Path(sys.argv[1])
def at(y): return np.datetime64(f'{y}-01-01','s').astype('int64')
def run(sub,base,step,block):
 path=root/sub/'private_predictions.npz'
 z=np.load(path)
 if step==3600:
  assert hashlib.sha256(path.read_bytes()).hexdigest()=='a23dff167ae199fe2df35e3f299819528f3eeed1ac97d9f0abc71e3b6bd81d01'
 else:
  h=hashlib.sha256()
  for k in z.files:h.update(k.encode());h.update(z[k].tobytes())
  assert h.hexdigest()=='9b43ac67c01ec84a4d53fdd4f680b07df83ead3fe0014b1d3eb5f09295ceb7a0'
 t,y,b=z['t'],z['y'].astype(bool),z[base]>z['prior']
 assert t.min()>=at(2017) and t.max()<at(2022) and (np.diff(t)>0).all()
 tr=t<at(2020); te=~tr
 years=[(t>=at(i))&(t<at(i+1)) for i in range(2017,2022)]
 prev=np.roll(b,1)
 contiguous=np.r_[False,np.diff(t)==step]
 contiguous2=contiguous & np.roll(contiguous,1)
 seen={b[tr].tobytes()}
 gates={k:[] for k in ('candidate_change','baseline_change','persist','static')}
 def bal(correct,g):
  return 50*(correct[g&y].mean()+correct[g&~y].mean())
 old=b==y
 for k in sorted(set(z.files)-{'t','y','prior','constant',base}):
  p=z[k]>z['prior']; code=p[tr].tobytes()
  if code in seen:continue
  seen.add(code);d=p!=b;dp=np.roll(d,1)
  candidates=dict(candidate_change=d&~dp&(b==prev)&contiguous,
   baseline_change=d&~dp&(b!=prev)&contiguous,
   persist=d&dp&np.roll(d,2)&contiguous2,static=d&contiguous2)
  for kind,g in candidates.items():
   assert not (g&~d).any()
   right=(b^g)==y
   delta=[float(bal(right,m)-bal(old,m)) for m in years[:3]]
   counts=[int((g&m).sum()) for m in years[:3]]
   gates[kind].append((min(delta),k,g,delta,counts))
 def metric(g,mask):
  return {'n':int(mask.sum()),'reference':float(bal(old,mask)),
   'score':float(bal((b^g)==y,mask)),'repairs':int((g&mask&~old).sum()),
   'harms':int((g&mask&old).sum())}
 def ci(g):
  dm=np.where(old[te],-1.,1.)*g[te]
  yy=y[te]
  rng=np.random.default_rng(31217)
  ix=(rng.integers(len(dm),size=(2048,-(-len(dm)//block),1))+np.arange(block))%len(dm)
  ix=ix.reshape(2048,-1)[:,:len(dm)]
  yd=yy[ix]; diff=dm[ix]
  ss=50*((yd*diff).sum(1)/yd.sum(1)+((~yd)*diff).sum(1)/(~yd).sum(1))
  return list(np.quantile(ss,[.025,.975]))
 out={}
 for kind,rr in gates.items():
  rr.sort(key=lambda r:(-r[0],r[1]))
  admissible=[r for r in rr if r[0]>1e-10 and min(r[4])>=10]
  win=admissible[0] if admissible else None
  g=win[2] if win else np.zeros(len(t),dtype=bool)
  out[kind]={'candidates':len(rr),'qualified':len(admissible),'winner':win[1] if win else None,
   'train_yearly_lift':win[3] if win else None,'train_flips':win[4] if win else None,
   'best_unfiltered_floor':rr[0][0],'monitor':[metric(g,m) for m in [te,*years[3:]]],'paired_ci':ci(g)}
 return out
print(json.dumps({'H1':run('exotic115','cut',3600,168),'J1':run('daily39','additive',86400,7)},indent=2))

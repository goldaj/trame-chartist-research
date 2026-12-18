from pathlib import Path
import numpy as np
import sys,hashlib,json

def run(path,base,alts,step,block):
 with np.load(path) as a:
  if step==3600:
   assert hashlib.sha256(path.read_bytes()).hexdigest()=="a23dff167ae199fe2df35e3f299819528f3eeed1ac97d9f0abc71e3b6bd81d01"
  else:
   hh=hashlib.sha256()
   for k in a.files:
    hh.update(k.encode());hh.update(a[k].tobytes())
   assert hh.hexdigest()=="9b43ac67c01ec84a4d53fdd4f680b07df83ead3fe0014b1d3eb5f09295ceb7a0"
  t,y,prior,p=[a[k] for k in ["t","y","prior",base]]
  mon=t>=int(np.datetime64("2020-01-01","s").astype(int))
  assert t.max()<int(np.datetime64("2022-01-01","s").astype(int))
  assert mon.sum()==({3600:17520,86400:731}[step])
  b=(p>prior)[mon]
  pred=np.array([(a[k]>prior)[mon] for k in alts])
 y=y[mon].astype(bool)
 ta=t[mon]
 _,ix=np.unique(ta//block,return_inverse=True)
 B=max(ix)+1
 d=np.array([np.bincount(ix,weights=y==c,minlength=B) for c in (0,1)])
 x=(pred==y).astype(int)-(b==y)
 num=np.array([[np.bincount(ix,weights=z*(y==c),minlength=B) for c in (0,1)] for z in x])
 theta=(num.sum(-1)/d.sum(-1)).mean(-1)
 design=np.random.default_rng(62109).multinomial(B,np.full(B,1/B),size=3000)
 db=d@design.T
 assert (db>0).all()
 boot=((num@design.T)/db).mean(1)
 diff=boot-theta[:,None]
 critical=float(np.quantile(diff.max(0),.95))
 return {"N":len(y),"blocks":int(B),"draws":len(design),"base":float((b[y].mean()+(~b[~y]).mean())/2),
  "critical":critical,"rows":{k:{"lift":float(theta[i]),"lower":float(theta[i]-np.quantile(diff[i],.95)),
  "lower_joint":float(theta[i]-critical),"repairs":int((x[i]>0).sum()),"harms":int((x[i]<0).sum())} for i,k in enumerate(alts)}}
H,D=map(Path,sys.argv[1:])
r={"h1":run(H,"cut",["hour","whole","min1","min5","only_shape","only_h1","min15"],3600,86400),
   "j1":run(D,"additive",["daily","compass","price","volume","twin","delayed","lean"],86400,604800)}
print(json.dumps(r,indent=2))

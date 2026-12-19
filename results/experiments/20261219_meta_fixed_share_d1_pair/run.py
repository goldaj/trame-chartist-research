import hashlib, json, sys
import numpy as np
D=86400
def stamp(s):return int(np.datetime64(s,"s").astype(int))
with np.load(sys.argv[1],allow_pickle=False) as z:
 hh=hashlib.sha256()
 for k in z.files:hh.update(k.encode());hh.update(z[k].tobytes())
 assert hh.hexdigest()=="9b43ac67c01ec84a4d53fdd4f680b07df83ead3fe0014b1d3eb5f09295ceb7a0"
 ticks=z["t"];assert ticks.max()<stamp("2022-01-01")
 dev=ticks>=stamp("2020-01-01")
 t=ticks[dev];assert len(t)==731 and np.all(np.diff(t)==D)
 y=z["y"];prior=z["prior"];e=np.c_[z["daily"]>prior,z["compass"]>prior]
 ref=(z["additive"]>prior)[dev]
def ba(p,q):
 return 50*(p[q].mean()+(~p[~q]).mean())
k=max(range(2),key=lambda j:ba(e[~dev,j],y[~dev]))
d=e[dev];q=y[dev]; o=t-D
def route(labels,delay,alpha,clock=1):
 seen=0; w=.5;p=[];active=-1; chosen=[]
 for i,origin in enumerate(o):
  while seen<i and t[seen]+delay*D<=origin:
   a=w*np.exp(-.5*(d[seen,0]!=labels[seen]))
   b=(1-w)*np.exp(-.5*(d[seen,1]!=labels[seen]))
   w=(1-alpha)*a/(a+b)+alpha*.5
   seen+=1
  if i%clock==0:active=0 if w>.5+1e-14 else 1 if w<.5-1e-14 else -1
  p.append(ref[i] if active<0 else d[i,active]); chosen.append(active)
 return np.array(p),np.array(chosen)
changed=q.copy();changed[200:]=~changed[200:]
a=route(q,1,.05)[0];c=route(changed,1,.05)[0]
assert np.array_equal(a[:202],c[:202])
out={"TWIN":(ref,np.full(len(t),-1)),"fixed_TRAIN":(d[:,k],np.full(len(t),k)),
 "fixed_share":route(q,1,.05),"no_share":route(q,1,0),"calendar28":route(q,1,.05,28),"delay7":route(q,7,.05)}
g=(t-t[0])//(7*D);n=int(g[-1])+1;s=np.random.default_rng(20219).integers(0,n,(2000,n))
def score(p,active):
 dif=p.astype(int)-ref.astype(int)
 stats=np.array([np.bincount(g,weights=w,minlength=n) for w in [q,~q,dif*q,-dif*~q]])
 up,down,rup,rdown=stats[:,s].sum(axis=2)
 assert (up>0).all() and (down>0).all()
 return {"BA":float(ba(p,q)),"lower95_vs_TWIN_pp":float(np.quantile(50*(rup/up+rdown/down),.05)),
 "repairs":int(((p==q)&(ref!=q)).sum()),"harms":int(((p!=q)&(ref==q)).sum()),
 "expert_changes":int((active[1:]!=active[:-1]).sum())}
print(json.dumps({"days":len(t),"fixed_selected":["daily","compass"][k],"bank":hh.hexdigest(),
 "results":{k:score(*v) for k,v in out.items()}},indent=2))

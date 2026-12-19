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
pi=y[~dev].mean();weights=(.5/(1-pi),.5/pi)
d=e[dev];q=y[dev]; o=t-D
def route(labels,delay,alpha,reweight=False):
 seen=0; w=.5;p=[];active=-1; chosen=[]
 for i,origin in enumerate(o):
  while seen<i and t[seen]+delay*D<=origin:
   loss=.5*(weights[int(labels[seen])] if reweight else 1.)
   a=w*np.exp(-loss*(d[seen,0]!=labels[seen]))
   b=(1-w)*np.exp(-loss*(d[seen,1]!=labels[seen]))
   w=(1-alpha)*a/(a+b)+alpha*.5
   seen+=1
  active=0 if w>.5+1e-14 else 1 if w<.5-1e-14 else -1
  p.append(ref[i] if active<0 else d[i,active]); chosen.append(active)
 return np.array(p),np.array(chosen)
changed=q.copy();changed[200:]=~changed[200:]
a=route(q,1,.05,True)[0];c=route(changed,1,.05,True)[0]
assert np.array_equal(a[:202],c[:202])
raw,balanced=route(q,1,.05),route(q,1,.05,True)
assert round(ba(raw[0],q),6)==54.269848
out={"TWIN":(ref,np.full(len(t),-1)), "uniform":raw, "class_balanced":balanced}
g=(t-t[0])//(7*D);n=int(g[-1])+1;s=np.random.default_rng(20219).integers(0,n,(2000,n))
def score(p,active,base=ref):
 dif=p.astype(int)-base.astype(int)
 stats=np.array([np.bincount(g,weights=w,minlength=n) for w in [q,~q,dif*q,-dif*~q]])
 up,down,rup,rdown=stats[:,s].sum(axis=2)
 assert (up>0).all() and (down>0).all()
 return {"BA":float(ba(p,q)),"up_recall":float(p[q].mean()),"not_up_recall":float((~p[~q]).mean()),"lower95_vs_comparator_pp":float(np.quantile(50*(rup/up+rdown/down),.05)),
 "repairs":int(((p==q)&(base!=q)).sum()),"harms":int(((p!=q)&(base==q)).sum()),
 "expert_changes":int((active[1:]!=active[:-1]).sum())}
print(json.dumps({"days":len(t),"TRAIN_up_frequency":float(pi),"changed_vs_uniform":int((raw[0]!=balanced[0]).sum()),"balanced_vs_uniform":score(*balanced,raw[0]),"bank":hh.hexdigest(),
 "results":{k:score(*v) for k,v in out.items()}},indent=2))

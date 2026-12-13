from pathlib import Path
import hashlib,json,sys,numpy as np
def run(path):
 f=Path(path);assert hashlib.sha256(f.read_bytes()).hexdigest()=="ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546"
 with np.load(f,allow_pickle=False) as z:t,y,q,p=[z[k] for k in ("t","y","cut","prior")]
 assert len(t)==43800 and (np.diff(t)>0).all() and (t%3600==0).all() and t[-1]<1640995200
 b=q>p;y=y.astype(bool);m=(abs(q-p)<=.01)[2:]
 old,prev,truth=y[:-2],y[1:-1],y[2:];base=b[2:];err1=b[1:-1]!=prev;err2=b[:-2]!=old
 keep=(t[1:-1]==t[2:]-3600)&(t[:-2]==t[2:]-7200)
 old,prev,truth,base,err1,err2,m=[s[keep] for s in (old,prev,truth,base,err1,err2,m)]
 n=len(truth); cut=np.datetime64("2020-01-01","s").astype(int)
 def ba(ok,y):return 50*(ok[y].mean()+ok[~y].mean())
 rng=np.random.default_rng(9417)
 ix=((rng.integers(0,n,(999,(n+671)//672))[:,:,None]+np.arange(672))%n).reshape(999,-1)[:,:n]
 def report(s):
  ok=s==truth;b=base==truth; trans=truth!=prev
  diff=ok.astype(int)-b.astype(int);sample=truth[ix];v=diff[ix]
  d=50*((sample*v).sum(1)/sample.sum(1)+((~sample)*v).sum(1)/(~sample).sum(1))
  early=t[2:][keep]<cut
  return dict(ba=ba(ok,truth), transition_ba=ba(ok,trans),
      acc_reversal=float(100*ok[trans].mean()),acc_persist=float(100*ok[~trans].mean()),
      repairs=[int((ok&~b&(truth==k)).sum()) for k in (0,1)],harms=[int((~ok&b&(truth==k)).sum()) for k in (0,1)],
      delta_ci=np.quantile(d,[.025,.975]).tolist(),early=ba(ok[early],truth[early]),late=ba(ok[~early],truth[~early]))
 variants={"base":base,"persist":prev,"after_error":np.where(err1,prev,base),"small_margin":np.where(m,prev,base),
           "persist_old":old,"after_error_old":np.where(err2,old,base),"small_margin_old":np.where(m,old,base)}
 print(json.dumps(dict(n=n,reversals=int((truth!=prev).sum()),opportunities=int((prev!=base).sum()),
            near_margin=int(m.sum()),oracle=ba((prev==truth)|(base==truth),truth),
            variants={k:report(s) for k,s in variants.items()}),indent=2))
if __name__=="__main__":run(sys.argv[1])

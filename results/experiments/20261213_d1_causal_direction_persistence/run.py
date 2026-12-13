from pathlib import Path
import hashlib,json,sys,numpy as np
def run(path):
 f=Path(path);assert hashlib.sha256(f.read_bytes()).hexdigest()=="2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383"
 with np.load(f,allow_pickle=False) as z:t,y,q,p=[z[k] for k in ("t","y","additive","prior")]
 assert len(t)==1826 and (np.diff(t)==86400).all() and (t%86400==0).all() and t[-1]<1640995200
 b=q>p;y=y.astype(bool);m=(abs(q-p)<=.01)[2:]
 old,prev,truth=y[:-2],y[1:-1],y[2:];base=b[2:];err1=b[1:-1]!=prev;err2=b[:-2]!=old
 assert np.array_equal(t[1:-1],t[2:]-86400) and np.array_equal(t[:-2],t[2:]-2*86400)
 n=len(truth); cut=np.datetime64("2020-01-01","s").astype(int)
 def ba(ok,y):return 50*(ok[y].mean()+ok[~y].mean())
 rng=np.random.default_rng(9417)
 ix=((rng.integers(0,n,(999,(n+27)//28))[:,:,None]+np.arange(28))%n).reshape(999,-1)[:,:n]
 def report(s):
  ok=s==truth;b=base==truth; trans=truth!=prev
  diff=ok.astype(int)-b.astype(int);sample=truth[ix];v=diff[ix]
  d=50*((sample*v).sum(1)/sample.sum(1)+((~sample)*v).sum(1)/(~sample).sum(1))
  early=t[2:]<cut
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

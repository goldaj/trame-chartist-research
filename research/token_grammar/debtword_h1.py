"""Parse words by repayment of signed candle-body balance."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.cancelwall_h1 import source
PROTOCOL="eeca765744edd71ed90f1b985553e09f67d64246"
def parse(x,fixed=False):
    a=np.zeros(len(x),int);h=np.zeros(len(x));s=h.copy();cross=np.zeros(len(x),bool)
    closed=a.copy();repaid=h.copy()
    for j in range(x.shape[1]):
        opened=a==0
        h[opened]=np.sign(x[opened,j])
        s+=x[:,j]
        cross|=(a>0)&(h!=0)&(s*h<=1e-12)
        a+=1
        finish=(a==6)|((not fixed)&cross)
        repaid[finish]+=h[finish]*cross[finish]
        closed+=finish
        a[finish]=0;s[finish]=0;cross[finish]=False
    return np.c_[closed/16,repaid/16,h*a/16,h*s/16],a
def check():
    x=np.array([[.25,-.75,.75],[.75,-.25,.25]])
    a,l=parse(x)
    assert a[:,0].tolist()==[1/16,0.] and l.tolist()==[1,3]
    b,k=parse(np.sign(x));assert k.tolist()==[1,1]
    c,j=parse(x,True);assert j.tolist()==[3,3] and not c[:,:2].any()
    t=np.arange(75)*tr.H1;x=np.tile([10.,14.,9.,11.,1.],(75,1));o=t[[55]]
    f,a=source(t,x,o);x[56:,:4]*=10
    g,b=source(t,x,o);assert a.all() and b.all();np.testing.assert_equal(f,g)
def run(out):
    check();folder=Path("input")
    assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.hourly(Path("."),54);t,y,p,q=(dt[x] for x in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);a,ok=source(ht,hx,t-tr.H1)
    op,hi,lo,cl=np.moveaxis(a,-1,0);r=np.clip(np.round(cl-op,12)/np.maximum(hi-lo,1e-14),-1,1)
    sg=np.sign(r);m=np.c_[r.mean(1),r[:,-1],sg.mean(1),sg[:,-1]]
    x,lx=parse(r);f,lf=parse(r,True);s,ls=parse(sg)
    obs=dict(cross=np.c_[m,x],fixed=np.c_[m,f],signs=np.c_[m,s],margins=m)
    pred={k:q.copy() for k in ("base",*obs)}
    adj=np.zeros(len(t),bool);mo=tr.month(t)
    for d in np.unique(mo):
        start=int(d.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.H1);ev=ok&(mo==d)
        if train.sum()<720 or not ev.any(): continue
        adj|=ev
        for kn,v in obs.items(): pred[kn][ev]=tr.fit(v,q,y,train,ev)
    assert adj.any() and all(np.array_equal(v[~adj],q[~adj]) for v in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
      open_fragment_pct={k:float(100*(v[adj]>0).mean()) for k,v in (("current",lx),("fixed",lf),("signs",ls))},
      closed_words_mean={k:float(16*v[adj,0].mean()) for k,v in (("current",x),("fixed",f),("signs",s))},
      structural_diff_vs_sign_pct=float(100*np.any(x[adj,:3]!=s[adj,:3],axis=1).mean()),
      pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))

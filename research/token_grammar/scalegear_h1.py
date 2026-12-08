"""H1-683: fixed-before-opening scale selection from completed days."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.cancelwall_h1 import source
from research.token_grammar.wickchoir import bars,read,summary
PROTOCOL="a050f6b412f3396180b855bfa85dc422a11da4ca"
def encode(h,x,end):
    today=(end-16*tr.H1)//tr.DAY*tr.DAY
    want=today[:,None]-np.arange(8,-1,-1)*tr.DAY
    assert np.all(want[:,-1]<end-15*tr.H1)
    j=np.minimum(np.searchsorted(h,want),len(h)-1)
    a=np.log(x[j,:4]);d=np.maximum(a[:,:,1]-a[:,:,2],0)
    med=np.c_[np.median(d[:,1:-1],axis=1),np.median(d[:,:-2],axis=1)]
    rat=np.divide(d[:,[-1,-2]],med,out=np.ones_like(med),where=med>0)
    ok=(h[j]==want).all(1)&(med>0).all(1)&(rat>0).all(1)
    gear=np.where(rat>1.25,2,np.where(rat<.75,8,4))
    body=np.divide(a[:,-1,3]-a[:,-1,0],d[:,-1],out=np.zeros(len(end)),where=d[:,-1]>0)
    return gear,np.c_[np.clip(np.log(np.maximum(rat[:,0],1e-10)),-2,2),body],ok
def phr(b,d,k):
    assert 16%k==0
    v=np.round(b.reshape(-1,16//k,k).sum(2),12);r=d.reshape(-1,16//k,k).sum(2)
    s=np.where(abs(v)>.1*r,np.sign(v),0)
    return np.c_[s[:,-1],s[:,-2],abs(s).mean(1),(s[:,:-1]*s[:,1:]==-1).mean(1),
                 np.cumprod(s[:,::-1]==s[:,-1:],axis=1).mean(1)]
def check():
    t=np.arange(13)*tr.DAY;raw=np.tile([10.,14.,8.,12.,1.],(13,1))
    o=np.array([t[10]+15*tr.H1,t[10]+16*tr.H1]);r,c,a=encode(t,raw,o)
    g=raw.copy();g[11:,:4]*=10
    s,d,b=encode(t,g,o);assert a.all() and b.all();np.testing.assert_equal(r,s);np.testing.assert_equal(c,d)
    raw[10,1]=30
    g,_,a=encode(t,raw,o);assert g[:,0].tolist()==[4,2]
    w=np.ones((1,16))
    for k in (2,4,8):np.testing.assert_equal(phr(w,w,k),[[1,1,1,0,1]])
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.hourly(Path("."),54);t,y,p,q=(dt[k] for k in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);day,dx=bars(ht,hx,tr.DAY,tr.H1);end=t-2*tr.H1
    x,ok=source(ht,hx,end);g,f,h=encode(day,dx,end);ok&=h
    op,hi,lo,cl=x.transpose(2,0,1);b=np.round(cl-op,12);d=np.round(hi-lo,12)
    z=np.where(abs(b)>.1*d,np.sign(b),0)
    f=np.c_[f,z.mean(1),abs(z).mean(1)];zz={k:phr(b,d,k) for k in (2,4,8)}
    def choose(i):
        return np.select([(i==2)[:,None],(i==8)[:,None]],[zz[2],zz[8]],default=zz[4])
    arms=dict(cross=choose(g[:,0]),inverse=choose(16//g[:,0]),lag=choose(g[:,1]),
              fixed2=zz[2],fixed4=zz[4],fixed8=zz[8])
    fs={k:np.c_[f,v] for k,v in arms.items()};fs["margins"]=f
    pred={k:q.copy() for k in ("base",*fs)};adj=np.zeros(len(t),bool);mo=tr.month(t)
    for m in np.unique(mo):
        start=int(m.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.H1);ev=ok&(mo==m)
        if train.sum()<720 or not ev.any():continue
        adj|=ev
        for kn,v in fs.items():pred[kn][ev]=tr.fit(v,q,y,train,ev)
    assert adj.any() and all(np.array_equal(w[~adj],q[~adj]) for w in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
      lengths={k:int(((g[:,0]==k)&adj).sum()) for k in (2,4,8)},different_lag=int(((g[:,0]!=g[:,1])&adj).sum()),
      decisions_vs_lag=int(((pred["cross"]>p)!=(pred["lag"]>p)).sum()),pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))

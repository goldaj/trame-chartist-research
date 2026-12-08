"""H1-677: TTL lexical boundaries and typed unfinished suffix."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.lyndonseal_h1 import Stream
PROTOCOL="4e9c1fa5c1fc7749208aabc59138449388265312"
def pack(t,z,period=None):
    a=np.r_[0,np.cumsum(z)].tolist()
    b=np.r_[0,np.cumsum(z!=0)].tolist()
    s=Stream(32);closed=None;base=0;prev=None;out=np.empty((len(t),8))
    def total(l,r):return a[r]-a[l]
    for i,(h,w) in enumerate(zip(t,z)):
        if prev is not None and h-prev!=tr.H1:
            s=Stream(32);closed=None;base=i
        prev=h
        if period is None:
            e=s.add(int(w))
            if e:
                l,r,at,f=e[-1];closed=(l+base,r+base,at+base,f)
            j=i+1-s.open()
        else:
            j=base+((i+1-base)//period)*period
            if j==i+1:closed=(j-period,i,i,False)
        if closed is None:f=[0,0,1,0,0]
        else:
            l,r,at,forced=closed
            assert l<=r<=at<=i
            f=[min((r+1-l)/32,1),float(np.clip(total(l,r+1)/32,-1,1)),
                min((i-r)/32,1),min((at-r)/32,1),int(forced)]
        assert 0<=i+1-j<32
        out[i]=[*f,(i+1-j)/32,total(j,i+1)/32,(b[i+1]-b[j])/32]
    return out
def check():
    t=np.arange(100)*tr.H1;z=np.tile(np.array([0,1,0,0,-1]),20)
    for k in (None,32,16):
        full=pack(t,z,k)
        z2=z.copy();z2[53:]=-z2[53:]
        np.testing.assert_equal(full[:53],pack(t,z2,k)[:53])
        np.testing.assert_equal(full[:53],pack(t[:53],z[:53],k))
    flat=pack(t,np.zeros_like(z))
    assert flat[30,5]==31/32 and flat[31,4]==1 and flat[31,5]==0
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.hourly(Path("."),54);t,y,p,q=(dt[k] for k in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);keep=(ht>int(np.datetime64("2012-01-01","s").astype(int)))&(ht<tr.END)
    ht=ht[keep];op,hi,lo,cl=np.log(hx[keep,:4]).T
    b=np.round(cl-op,12); span=np.round(hi-lo,12)
    z=np.where(abs(b)>.1*span,np.sign(b),0).astype(int)
    i=np.searchsorted(ht,t-2*tr.H1);assert np.array_equal(ht[i],t-2*tr.H1)
    w=z[i[:,None]-np.arange(15,-1,-1)]
    ok=(ht[i[:,None]-np.arange(15,-1,-1)]==ht[i,None]-np.arange(15,-1,-1)*tr.H1).all(1)
    f=np.c_[w.mean(1),abs(w).mean(1),w[:,-4:].mean(1),abs(w[:,-4:]).mean(1)]
    v=pack(ht,z)[i];sizes=[16,32]
    fs=dict(cross=np.c_[f,v],closed=np.c_[f,v[:,:5]],margins=f)
    for k in sizes:fs["fixed"+str(k)]=np.c_[f,pack(ht,z,k)[i]]
    pred={k:q.copy() for k in ("base",*fs)};adj=np.zeros(len(t),bool);mo=tr.month(t)
    for month in np.unique(mo):
        start=int(month.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.H1);ev=ok&(mo==month)
        if train.sum()<720 or not ev.any():continue
        adj|=ev
        for kn,x in fs.items():pred[kn][ev]=tr.fit(x,q,y,train,ev)
    assert adj.any() and all(np.array_equal(w[~adj],q[~adj]) for w in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
      changed_from_cross={k:int(((pred["cross"]>p)!=(w>p)).sum()) for k,w in pred.items() if k!="cross"},
      median_open_hours=float(np.median(32*v[adj,5])),
      forced_latest=int((v[adj,4]==1).sum()),pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))

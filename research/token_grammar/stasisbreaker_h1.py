from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.cancelwall_h1 import source
PROTOCOL="7c421371f3e13d23199a40c3134526f34abf4d44"
def trip(s):
    return (s[:,2:]!=0)&(s[:,2:]==s[:,1:-1])&(s[:,2:]==s[:,:-2])
def cut(s):
    t=trip(s);ok=t.any(1);return np.where(ok,t.argmax(1)+3,8),ok
def glyph(s,b,fix=False):
    if fix:c=np.full(len(s),6);ok=trip(s)[:,3]
    else:c,ok=cut(s)
    f=np.arange(10)[None,:]<c[:,None];row=np.arange(len(s))
    return np.c_[c/10,ok,s[row,c-1]*ok,(b*f).sum(1)/c,(b*~f).sum(1)/(10-c)]
def encode(a):
    op,hi,lo,cl=a.transpose(2,0,1)
    d=np.round(cl-op,12);w=np.round(hi-lo,12)
    r=np.divide(abs(d),w,out=np.zeros_like(d),where=w>0)
    th=np.median(r[:,:6],axis=1);s=np.sign(r[:,6:]-th[:,None]);b=np.sign(d[:,6:])
    p=np.roll(s[:,:8],2,axis=1);np.testing.assert_equal(np.sort(p,axis=1),np.sort(s[:,:8],axis=1))
    m=np.c_[th,s.mean(1),(s!=0).mean(1),b.mean(1)]
    return m,glyph(s[:,:8],b),glyph(p,b),glyph(s[:,:8],b,True)
def fixture():
    x=np.array([[1,1,1,-1,1,-1,1,-1]])
    assert cut(x)[0][0]==3
    x[:,3:]=-1
    assert cut(x)[0][0]==3
    w=np.array([[1,-1,1,-1,1,-1,0,0]])
    assert cut(w)[0][0]==8 and not cut(w)[1][0]
def check():
    fixture()
    t=np.arange(80)*tr.H1;x=np.tile([10.,14.,8.,12.,1.],(80,1));o=t[[55]]
    f,a=source(t,x,o-2*tr.H1);x[54,3]=8;y,b=source(t,x,o-2*tr.H1)
    assert a.all() and b.all();np.testing.assert_equal(encode(f),encode(y))
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.hourly(Path("."),54);t,y,p,q=(dt[x] for x in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);end=t-2*tr.H1
    a,ok=source(ht,hx,end);m,z,w,f=encode(a)
    obs=dict(cross=np.c_[m,z],rotate=np.c_[m,w],fixed=np.c_[m,f],margins=m)
    pred={k:q.copy() for k in ("base",*obs)};adj=np.zeros(len(t),bool);mo=tr.month(t)
    for d in np.unique(mo):
        start=int(d.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.H1);ev=ok&(mo==d)
        if train.sum()<720 or not ev.any():continue
        adj|=ev
        for kn,x in obs.items():pred[kn][ev]=tr.fit(x,q,y,train,ev)
    assert adj.any() and all(np.array_equal(v[~adj],q[~adj]) for v in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
      differing_word_vs_rotate=int((z[adj]!=w[adj]).any(1).sum()),
      boundary_triggered=int((z[adj,1]>0).sum()),boundaries_differ_vs_rotate=int((z[adj,0]!=w[adj,0]).sum()),
      decisions_vs_rotate=int(((pred["cross"]>p)!=(pred["rotate"]>p)).sum()),
      decisions_vs_margins=int(((pred["cross"]>p)!=(pred["margins"]>p)).sum()),
      pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))

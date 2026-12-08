from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.cancelwall_h1 import source
PROTOCOL="607b76ef59ad432cec55b74cd1a803148ac37e1f"
def letters(x):
    v=np.lib.stride_tricks.sliding_window_view(x,3,axis=1)
    r=np.argsort(v,axis=2,kind="stable")
    return r[:,:,0]*3+r[:,:,1]
def boundary(x):
    z=letters(x[:,:12]);seen=np.zeros((len(x),9),bool);cut=np.full(len(x),12);j=np.arange(len(x))
    for k in range(z.shape[1]):
        seen[j,z[:,k]]=True
        newly=(cut==12)&(seen.sum(1)>=4)
        cut[newly]=k+3
    return cut
def glyph(s,c,r):
    z=letters(s);i=np.arange(14)[None,:]
    left=i+2<c[:,None];right=i>=c[:,None]
    count=lambda mask: sum(((z==k)&mask).any(1) for k in range(9))/6
    j=np.arange(len(s));return np.c_[c/16,(s[j,c-1]-s[:,0])/r,(s[:,-1]-s[j,c])/r,count(left),count(right)]
def encode(a):
    s=np.round(a[:,:,3],12)
    d=np.ptp(s,axis=1);r=np.where(d>0,d,1)
    m=np.c_[(s[:,-1]-s[:,0])/r,d,np.sign(s[:,-1,None]-s[:,:-1]).mean(1)]
    c=boundary(s); w=boundary(np.roll(s[:,:12],3,axis=1))
    return m,glyph(s,c,r),glyph(s,w,r),glyph(s,np.full(len(s),8),r)
def fixture():
    x=np.array([[0,1,2,0,3,2,1,4,5,6,7,8,9,10,11,12]])
    assert boundary(x)[0]==6 and boundary(np.sort(x,axis=1))[0]==12
    x[0,6:]=100
    assert boundary(x)[0]==6
def check():
    fixture()
    t=np.arange(80)*tr.H1;x=np.tile([10.,14.,8.,12.,1.],(80,1));o=t[[55]]
    f,a=source(t,x,o-2*tr.H1);x[54,3]=8;y,b=source(t,x,o-2*tr.H1)
    assert a.all() and b.all();np.testing.assert_equal(encode(f),encode(y))
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.daily_record(Path("."),38);t,y,p,q=(dt[x] for x in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);end=t-tr.DAY-2*tr.H1
    a,ok=source(ht,hx,end);m,z,w,f=encode(a)
    obs=dict(cross=np.c_[m,z],rotate=np.c_[m,w],fixed=np.c_[m,f],margins=m)
    pred={k:q.copy() for k in ("base",*obs)};adj=np.zeros(len(t),bool);mo=tr.month(t)
    for d in np.unique(mo):
        start=int(d.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.DAY);ev=ok&(mo==d)
        if train.sum()<90 or not ev.any():continue
        adj|=ev
        for kn,x in obs.items():pred[kn][ev]=tr.fit(x,q,y,train,ev)
    assert adj.any() and all(np.array_equal(v[~adj],q[~adj]) for v in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
      adaptive_early=int((z[adj,0]<.75).sum()),different_boundaries=int((z[adj,0]!=w[adj,0]).sum()),
      differing_word_vs_rotate=int((z[adj]!=w[adj]).any(1).sum()),
      decisions_vs_rotate=int(((pred["cross"]>p)!=(pred["rotate"]>p)).sum()),
      decisions_vs_margins=int(((pred["cross"]>p)!=(pred["margins"]>p)).sum()),
      pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))

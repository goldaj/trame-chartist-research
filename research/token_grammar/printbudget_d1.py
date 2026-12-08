from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.cancelwall_h1 import source
from research.token_grammar import printtexture_d1 as pt
PROTOCOL="9c8198e37d25d3d42a183a9a34850a0e971d8dae"
def join(end,g):
    hours=end[:,None]-np.arange(15,-1,-1)[None,:]*tr.H1
    a=np.array([[g.get(int(h),(np.nan,np.nan)) for h in hs] for hs in hours])
    ok=np.isfinite(a).all(axis=(1,2))
    a[~ok]=0
    return a,ok
def split(x,b):
    m=(np.cumsum(x,axis=1)>=b[:,None])&(b[:,None]>0)
    ok=m.any(1);return np.where(ok,m.argmax(1)+1,8),ok
def glyph(s,c,ok):
    row=np.arange(len(s));j=c+6
    d=np.maximum(s[:,:,1].max(1)-s[:,:,2].min(1),1e-14)
    return np.c_[c/10,ok,(s[row,j-1,3]-s[:,6,0])/d,(s[:,-1,3]-s[row,j,0])/d]
def encode(s,a):
    b=a[:,:6].sum(1);p=a[:,6:14]
    d=np.maximum(s[:,:,1].max(1)-s[:,:,2].min(1),1e-14)
    m=np.c_[a[:,6:].mean(1)/np.maximum(b/6,1e-14),(s[:,-1,3]-s[:,0,0])/d,d]
    c,z=split(p[:,:,1],b[:,1]); f,q=split(p[:,:,0],b[:,0])
    w,r=split(np.roll(p[:,:,1],3,axis=1),b[:,1])
    return m,glyph(s,c,z),glyph(s,w,r),glyph(s,f,q),glyph(s,np.full(len(a),6),np.ones(len(a),bool))
def check():
    x=np.array([[6,1,1,1,1,1,1,1]]);b=np.array([5])
    assert split(x,b)[0][0]==1 and split(np.roll(x,3,axis=1),b)[0][0]>1
    x[:,1:]=0
    assert split(x,b)[0][0]==1
    t=np.array([24*tr.H1]);g={h*tr.H1:(.1,.2) for h in range(9,25)}
    a,x=join(t,g);g[25*tr.H1]=(.3,.4);b,y=join(t,g)
    assert x.all() and y.all();np.testing.assert_equal(a,b)
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.daily_record(Path("."),38);t,y,p,q=(dt[x] for x in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);end=t-tr.DAY-2*tr.H1
    a,ok=source(ht,hx,end);g,pins=pt.extract();b,valid=join(end,g);ok&=valid&(b[:,:6].sum(1)>0).all(1);m,z,w,u,f=encode(a,b)
    obs=dict(cross=np.c_[m,z],rotate=np.c_[m,w],volume=np.c_[m,u],fixed=np.c_[m,f],margins=m)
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
      archives=pins,triggered=int((z[adj,1]>0).sum()),different_cut_vs_volume=int((z[adj,0]!=u[adj,0]).sum()),
      differing_word_vs_rotate=int((z[adj]!=w[adj]).any(1).sum()),
      decisions_vs_rotate=int(((pred["cross"]>p)!=(pred["rotate"]>p)).sum()),
      decisions_vs_margins=int(((pred["cross"]>p)!=(pred["margins"]>p)).sum()),
      pooled=summary(t,y,p,pred),support=summary(t[adj],y[adj],p[adj],{k:v[adj] for k,v in pred.items()}))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))

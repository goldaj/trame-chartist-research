from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.cancelwall_h1 import source
from research.token_grammar import printtexture_d1 as pt
from research.token_grammar.printbudget_d1 import join
PROTOCOL="ec0597688cd438ba682fdd06b2c71853f6c43097"
def glyph(x,s,fixed=False):
    exists=(x!=0).any(1)
    first=x[np.arange(len(x)),(x!=0).argmax(1)]*exists
    hits=(x==-first[:,None])&exists[:,None]
    n=np.where(hits.any(1),hits.argmax(1)+1,0)
    if fixed:n=np.full(len(x),5)
    tail=s*(np.arange(10)[None,:]>=n[:,None])
    return np.c_[n/10,first,tail.sum(1)/np.maximum(abs(tail).sum(1),1e-14)]
def encode(s,a):
    volume,n=a.transpose(2,0,1)
    size=volume/np.maximum(n,1e-14)
    b=n[:,6:]-np.median(n[:,:6],axis=1)[:,None]
    c=size[:,6:]-np.median(size[:,:6],axis=1)[:,None]
    x=np.where(b*c<0,np.sign(b),0)
    j=np.r_[0,np.roll(np.arange(1,9),3),9]
    d=np.round(s[:,6:,3]-s[:,6:,0],12)
    m=np.c_[(x==1).mean(1),(x==-1).mean(1),d.sum(1)/np.maximum(abs(d).sum(1),1e-14)]
    return m,glyph(x,d),glyph(x[:,j],d),glyph(x,d,True)
def check():
    x=np.array([[0,1,1,0,-1,*[0]*5]]);s=np.arange(10)[None,:]-2
    assert glyph(x,s)[0,0]==.5 and glyph(-x,s)[0,1]==-1
    assert glyph(abs(x),s)[0,0]==0
    t=np.array([24*tr.H1]);g={h*tr.H1:(.1,.2) for h in range(9,25)}
    a,x=join(t,g);g[25*tr.H1]=(.3,.4);b,y=join(t,g)
    assert x.all() and y.all();np.testing.assert_equal(a,b)
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.daily_record(Path("."),38);t,y,p,q=(dt[x] for x in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);end=t-tr.DAY-2*tr.H1
    a,ok=source(ht,hx,end);g,pins=pt.extract();b,valid=join(end,g);ok&=valid&(b[:,:,1]>0).all(1);m,z,w,f=encode(a,b)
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
      archives=pins,triggered=int((z[adj,0]>0).sum()),different_cut_vs_rotate=int((z[adj,0]!=w[adj,0]).sum()),
      repair=int((((pred["cross"]>p)==y)&((pred["base"]>p)!=y)).sum()),degrade=int((((pred["cross"]>p)!=y)&((pred["base"]>p)==y)).sum()),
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

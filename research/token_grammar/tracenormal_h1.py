from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.cancelwall_h1 import source
PROTOCOL="c03823d9c3a055acc85b92a163cdfc29d0f472b2"
def rewrite(a,unconstrained=False):
    a=a.copy();n,k,_=a.shape
    j=np.broadcast_to(np.arange(k),(n,k)).copy()
    count=np.zeros(n,int)
    for _ in range(k):
        for i in range(k-1):
            fits=(a[:,i,3]>a[:,i+1,3]) if unconstrained else (a[:,i,2]>a[:,i+1,1])
            count+=fits
            a[fits,i],a[fits,i+1]=a[fits,i+1],a[fits,i]
            j[fits,i],j[fits,i+1]=j[fits,i+1],j[fits,i]
    assert (count<=k*(k-1)/2).all()
    return a,j,count
def word(a,unconstrained=False):
    b,j,c=rewrite(a,unconstrained)
    last=(j==7).argmax(1)
    z=np.sign(np.round(b[:,-1,3]-b[:,-1,0],12))
    q=np.sign(np.round(a[:,-1,3]-a[:,-1,0],12))
    return np.c_[c/28,(last-7)/7,z-q]
def encode(a):
    s=np.round(a[:,-8:,:4],12)
    l,h=np.triu_indices(8,1)
    dis=(s[:,l,2]>s[:,h,1])|(s[:,h,2]>s[:,l,1])
    m=np.c_[np.sign(s[:,-1,None,3]-s[:,:-1,3]).mean(1),dis.mean(1),np.sign(s[:,:,3]-s[:,:,0]).mean(1)]
    j=np.r_[0,np.roll(np.arange(1,7),5),7]
    return m,word(s),word(s[:,j]),word(s,True)
def fixture():
    x=np.array([[[3,5,3,4],[1,2,1,1.5],[1,6,0,2]]])
    a,j,n=rewrite(x)
    np.testing.assert_equal(j,[[1,0,2]]);assert n[0]==1
    b,k,c=rewrite(a);np.testing.assert_equal(b,a);assert c[0]==0
    assert rewrite(x,True)[2][0]==2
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
    obs=dict(cross=np.c_[m,z],rotate=np.c_[m,w],margins=m,unconstrained=np.c_[m,f])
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
      some_swaps=int((z[adj,0]>0).sum()),difference_vs_plain=int((z[adj]!=f[adj]).any(1).sum()),
      decisions_vs_rotate=int(((pred["cross"]>p)!=(pred["rotate"]>p)).sum()),
      decisions_vs_margins=int(((pred["cross"]>p)!=(pred["margins"]>p)).sum()),
      pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))

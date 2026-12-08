from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.cancelwall_h1 import source
PROTOCOL="56079d066c645f338e93eb3c8e16220f01091fee"
C=np.array([[-.5,-.5],[-.5,.5],[.5,-.5],[.5,.5]])
def letters(x,c):
    return ((x[...,None,:]-c)**2).sum(-1).argmin(-1)
def trainbook(x):
    y=x.reshape(-1,2);c=C.copy()
    for _ in range(6):
        k=letters(y,c)
        for j in range(len(c)):
            if (k==j).any():c[j]=y[k==j].mean(0)
    return c
def word(u,c,offset=0):
    a=letters(u,c);x=a[:,0];y=(a[:,1]+offset)%4
    return np.c_[x==y,np.exp(-((c[x]-c[y])**2).sum(1))],a
def encode(a):
    op,hi,lo,cl=np.round(a[:,:,:4],12).reshape(len(a),2,8,4).transpose(3,0,1,2)
    b=cl-op
    u=np.maximum(hi-np.maximum(op,cl),0)
    v=np.maximum(np.minimum(op,cl)-lo,0)
    x=b.sum(-1)/np.maximum(abs(b).sum(-1),1e-14)
    y=(u-v).sum(-1)/np.maximum((u+v).sum(-1),1e-14)
    return np.stack((x,y),axis=2)
def check():
    x=np.array([C[[0,0]],C[[3,3]]])
    a,_=word(x,C);b,_=word(x,C,1)
    assert a[:,0].all() and not b[:,0].any()
    v=np.concatenate((x,np.array([C[[0,3]]])))
    c=trainbook(v[:2]);v[2]*=70
    np.testing.assert_equal(c,trainbook(v[:2]))
    t=np.arange(80)*tr.H1;d=np.tile([10.,14.,8.,12.,1.],(80,1));o=t[[55]]
    f,a=source(t,d,o-2*tr.H1);d[54,3]=8;y,b=source(t,d,o-2*tr.H1)
    assert a.all() and b.all();np.testing.assert_equal(encode(f),encode(y))
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.daily_record(Path("."),38);t,y,p,q=(dt[x] for x in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);end=t-tr.DAY-2*tr.H1
    a,ok=source(ht,hx,end);u=encode(a);m=u.reshape(len(t),4)
    names=("base","cross","rotate","fixed","margins")
    pred={k:q.copy() for k in names};adj=np.zeros(len(t),bool);mo=tr.month(t)
    count=np.zeros(4,int);diff=0;fixed_change=0;classes=0
    for d in np.unique(mo):
        start=int(d.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.DAY);ev=ok&(mo==d)
        if train.sum()<90 or not ev.any():continue
        adj|=ev
        book=trainbook(u[train])
        z,k=word(u,book);w,_=word(u,book,1);f,_=word(u,C)
        count+=np.bincount(k[ev].ravel(),minlength=4)
        classes+=int(len(np.unique(k[ev]))==4)
        diff+=int((z[ev]!=w[ev]).any(1).sum())
        fixed_change+=int((z[ev]!=f[ev]).any(1).sum())
        obs=dict(cross=np.c_[m,z],rotate=np.c_[m,w],fixed=np.c_[m,f],margins=m)
        for kn,x in obs.items():pred[kn][ev]=tr.fit(x,q,y,train,ev)
    assert adj.any() and all(np.array_equal(v[~adj],q[~adj]) for v in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
      lexeme_counts_foldwise=count.tolist(),months_all_classes=classes,
      differing_word_vs_rotate=diff,differing_word_vs_fixed=fixed_change,
      decisions_vs_rotate=int(((pred["cross"]>p)!=(pred["rotate"]>p)).sum()),
      decisions_vs_margins=int(((pred["cross"]>p)!=(pred["margins"]>p)).sum()),
      pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))

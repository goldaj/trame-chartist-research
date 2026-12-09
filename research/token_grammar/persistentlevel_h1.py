"""H1-779: learn an anchor from older consecutive touches."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.cancelwall_h1 import source
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.typedstack_d1 import word

PROTOCOL="bc2cd28e12a1a16e484d30c6caa4c4437c6c12fe"
def pick(touch,g,med,mode):
    if mode=="rotated":
        touch=touch[:,[0,2,4,6,1,3,5,7]]
    start=np.zeros_like(touch[:,0],dtype=int);length=start.copy()
    for i in range(8):
        start=np.where(touch[:,i],1+start,0)
        length=np.maximum(length,start)
    count=touch.sum(1)
    first=count if mode=="count" else length
    second=count if mode!="count" else np.zeros_like(count)
    # lexsort: last key primary. Stable lowest index after ties.
    ix=np.lexsort((np.broadcast_to(np.arange(g.shape[1]),g.shape),np.round(abs(g-med[:,None]),12),-second,-first),axis=1)[:,0]
    return np.take_along_axis(g,ix[:,None],1)[:,0]
def fields(x):
    past=x[:,:8];s=x[:,8:]
    lo=past[:,:,2].min(1);width=past[:,:,1].max(1)-lo
    width=np.where(width>1e-14,width,1.)
    a=np.round((past-lo[:,None,None])/width[:,None,None],12)
    z=np.round((s-lo[:,None,None])/width[:,None,None],12)
    med=np.round(np.median(a[:,:,3],axis=1),12)
    grid=np.broadcast_to(np.arange(17)/16,(len(x),17))
    hits=(a[:,:,1,None]>=grid[:,None,:])&(a[:,:,2,None]<=grid[:,None,:])
    levels={m:pick(hits,grid,med,m) for m in ("longest","count","rotated")}
    levels["median"]=med
    def column(a):
        u=a[:,None];o=z[:,:,0];c=z[:,:,3]
        up=(o<u)&(c>u);down=(o>u)&(c<u)
        wick=(z[:,:,2]<=u)&(z[:,:,1]>=u)&((u<np.minimum(o,c))|(u>np.maximum(o,c)))
        reduce=lambda q:q.reshape(-1,2,4).mean(2)
        return np.c_[reduce(np.sign(c-u)),reduce(up.astype(int)-down),reduce(wick),c[:,-1]-a]
    w=word(s).reshape(-1,2,2,4)
    base=np.c_[w.mean(3).reshape(-1,4),abs(w).mean(3).reshape(-1,4)]
    return dict(cross=np.c_[base,column(levels["longest"])],counts=np.c_[base,column(levels["count"])],
        rotated=np.c_[base,column(levels["rotated"])],median=np.c_[base,column(med)],margins=base),levels
def check():
    touch=np.zeros((1,8,2),bool);touch[0,::2,0]=True;touch[0,:4,1]=True
    g=np.array([[0.,1.]]);m=np.array([.1])
    assert pick(touch,g,m,"longest")[0]==1 and pick(touch,g,m,"count")[0]==0
    t=np.arange(100)*tr.H1;x=np.tile([10.,14.,8.,12.,1.],(100,1))
    o=t[[60]]-2*tr.H1;f,g=source(t,x,o);x[59:,:4]*=10;ff,gg=source(t,x,o)
    assert g.all() and gg.all()
    m=fields(f)[0]
    for k,v in m.items():
        np.testing.assert_equal(v,fields(ff)[0][k])
        np.testing.assert_equal(v,fields(f+np.log(4))[0][k])
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.hourly(Path("."),54);t,y,p,q=(dt[k] for k in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);x,ok=source(ht,hx,t-2*tr.H1)
    choices,levels=fields(x)
    pred={k:q.copy() for k in ("base",*choices)}
    adj=np.zeros(len(t),bool);mo=tr.month(t)
    for m in np.unique(mo):
        start=int(m.astype("datetime64[s]").astype(int))
        hist=np.flatnonzero(ok&(t<start-20*tr.H1))[-1440:];ev=ok&(mo==m)
        if len(hist)<720 or not ev.any():continue
        train=np.zeros(len(t),bool);train[hist]=True;adj|=ev
        assert t[train].max()<t[ev].min()
        for k,v in choices.items():pred[k][ev]=tr.fit(v,q,y,train,ev)
    assert adj.any() and all(np.array_equal(w[~adj],q[~adj]) for w in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
      level_changes={k:float(np.mean(z[adj]!=levels['longest'][adj])) for k,z in levels.items()},
      changed_vs_cross={k:int(np.sum((v>p)!=(pred['cross']>p))) for k,v in pred.items()},
      repairs_harms={k:[int(np.sum(((w>p)==y)&((q>p)!=y))),int(np.sum(((w>p)!=y)&((q>p)==y)))] for k,w in pred.items()},pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))



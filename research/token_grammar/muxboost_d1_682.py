"""D1-682: matched stump and paired-condition boosting capacity."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr

from research.token_grammar.wickchoir import read,summary
PROTOCOL="a8cfcd9062cfcf82a59f3ad97bd70f09101af032"
def gather(ht,hx,end):
    want=end[:,None]-np.arange(15,-1,-1)*tr.H1
    i=np.minimum(np.searchsorted(ht,want),len(ht)-1)
    return hx[i],np.all(ht[i]==want,axis=1)
def vocabulary(x):
    body=np.round(np.log(x[:,:,3]/x[:,:,0]),12)>0
    vol=x[:,:,4];return 2*body.astype(int)+(vol>np.median(vol,axis=1,keepdims=True))
def features(w):
    hist=w[:,:15];z=w[:,15];labels=np.arange(4);sgn=np.where(labels>=2,1,-1)
    def age(mask):return np.min(np.where(mask,np.arange(15,0,-1)[None,:,None],16),axis=1)
    flags=hist[:,:,None]==labels
    g=np.c_[flags.mean(1),sgn*((w[:,8:,None]==labels).mean(1)-(w[:,:8,None]==labels).mean(1))]
    a=age(flags);b=age(flags[:,::-1])
    c=np.minimum(age(hist[:,:,None]//2==labels//2),age(hist[:,:,None]%2==labels%2))
    def add(u):return np.c_[g,u/16,u[np.arange(len(w)),z]*sgn[z]/16]
    return dict(cross=add(a),reverse=add(b),factor=add(c),fields=g),a
def check():
    w=np.array([[0,3]*7+[0,3],[1,2]*7+[1,3]])
    _,a=features(w)
    assert a[0,3]==2 and a[1,3]==16
    np.testing.assert_equal(np.sort(w[0,:14]//2),np.sort(w[1,:14]//2))
    np.testing.assert_equal(np.sort(w[0,:14]%2),np.sort(w[1,:14]%2))
    t=np.arange(80)*tr.H1;x=np.tile([10.,14.,8.,12.,1.],(80,1));o=t[[55]]-2*tr.H1
    f,a=gather(t,x,o);x[54:]*=10;g,b=gather(t,x,o)
    assert a.all() and b.all();np.testing.assert_equal(vocabulary(f),vocabulary(g))
def boost(v,q,y,train,ev,depth):
    center=np.median(v[train],axis=0);trainbit=(v[train]>center).astype(int);testbit=(v[ev]>center).astype(int)
    n=v.shape[1];blocks=2**depth
    if depth==2:
        trainbit=2*trainbit+np.roll(trainbit,-1,axis=1)
        testbit=2*testbit+np.roll(testbit,-1,axis=1)
    a=np.eye(blocks)[trainbit].reshape(-1,n*blocks)
    count=a.sum(0);factor=np.where(count>=16,1/(count+16),0.)
    r=y[train]-q[train];cs=np.zeros(ev.sum());ans={}
    for step in range(1,33):
        res=a.T@r;gain=(res**2*factor).reshape(n,blocks).sum(1)
        k=int(np.argmax(gain));w=(res*factor).reshape(n,blocks)[k]
        r-=.1*w[trainbit[:,k]];cs+=.1*w[testbit[:,k]]
        if step in (8,32):ans[step]=np.clip(q[ev]+.5*cs,0,1)
    return ans
def xorcheck():
    x=np.tile([[0,0],[0,1],[1,0],[1,1]],(64,1))
    y=np.logical_xor(x[:,0],x[:,1]);q=np.full(len(y),.5)
    train=np.arange(len(y))<128
    np.testing.assert_equal(boost(x,q,y,train,~train,1)[8],q[~train])
    a=boost(x,q,y,train,~train,2)[8];assert np.array_equal(a>.5,y[~train])
    yy=y.copy();yy[~train]=~yy[~train];np.testing.assert_equal(boost(x,q,yy,train,~train,2)[8],a)
def run(out):
    xorcheck()
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.daily_record(Path("."),38);t,y,p,q=(dt[k] for k in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);end=t-tr.DAY-2*tr.H1
    x,ok=gather(ht,hx,end);w=vocabulary(x);fs,a=features(w);v=fs['cross']
    pred={k:q.copy() for k in ("base","cross","ridge","depth2_32","depth1_8","depth1_32")};adj=np.zeros(len(t),bool);mo=tr.month(t)
    for m in np.unique(mo):
        start=int(m.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.DAY);ev=ok&(mo==m)
        if train.sum()<90 or not ev.any():continue
        adj|=ev
        pred["ridge"][ev]=tr.fit(v,q,y,train,ev)
        for depth in (1,2):
            for step,result in boost(v,q,y,train,ev,depth).items():
                name="cross" if (depth,step)==(2,8) else f"depth{depth}_{step}"
                pred[name][ev]=result
    assert adj.any() and all(np.array_equal(w[~adj],q[~adj]) for w in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
      leaves_per_learner={str(d):2**d for d in (1,2)},maximum_leaves_per_ensemble={f"{d}_{s}":(2**d)*s for d in (1,2) for s in (8,32)},
      repairs_harms={k:[int(np.sum(((w>p)==y)&((q>p)!=y))),int(np.sum(((w>p)!=y)&((q>p)==y)))] for k,w in pred.items()},pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))



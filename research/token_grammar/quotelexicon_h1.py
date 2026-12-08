"""H1-669: a frozen context-indexed alphabet of quoteable triplets."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.cancelwall_h1 import source
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.quoteparse_d1 import vocab,parse,pack,check as check_local
PROTOCOL="c73df5eaa4516a3a96db300088a6c1395ffacca1"
def ids(a):
    x=a+1;return 9*x[:,:-2]+3*x[:,1:-1]+x[:,2:]
def localbook(a):
    n=len(a);b=np.zeros((n,27),bool)
    np.put_along_axis(b,ids(a),True,axis=1)
    return b
def ranks(a):
    local=ids(a);kind=a[:,-1]+1
    n=np.bincount((local+27*kind[:,None]).ravel(),minlength=81).reshape(3,27)
    pool=n.sum(0);key=np.arange(27);allrank=np.argsort(np.argsort(-pool,kind="stable"))
    r=np.stack([np.argsort(np.lexsort((np.where(c>0,key,allrank),-c))) for c in n])
    return r,allrank,n
def fastpack(w,book):
    n,k=w.shape;start=np.zeros(n,int);quote=start.copy();ss=quote.copy();last=np.full(n,-1)
    row=np.arange(n);omega=ids(w)
    for j in range(2,k):
        hit=start==j-2
        q=hit&book[row,omega[:,j-2]]
        quote+=3*q;ss+=np.where(q,w[:,j-2:j+1].sum(1),0)
        start+=np.where(q,3,hit)
        last=np.where(q,j,last)
        assert np.all((start<=j+1)&(j+1-start<=2))
    return np.c_[quote,start-quote,k-1-last,ss]/k
def words(x):
    op,hi,lo,cl=x.transpose(2,0,1)
    b=np.round(cl-op,12); span=np.round(hi-lo,12)
    z=np.where(abs(b)>.1*span,np.sign(b),0).astype(int)
    return z[:,:8],z[:,8:]
def check():
    check_local()
    a=np.array([[1,1,-1,-1,-1,-1,-1,-1],[0,0,0,0,0,0,0,0]])
    b=np.array([[1,1,-1,-1,1,1,-1,0],[1,1,0,0,0,0,-1,-1]])
    d=localbook(a);r,g,n=ranks(a)
    k=d.sum(1)
    for p,w,v in zip(a,b,fastpack(b,d)):np.testing.assert_equal(v,pack(*parse(w,vocab(p))))
    assert np.array_equal((r[a[:,-1]+1]<k[:,None]).sum(1),k)
    assert np.array_equal(r[2],g)
    t=np.arange(80)*tr.H1;x=np.tile([10.,14.,8.,12.,1.],(80,1))
    o=t[[55]]-2*tr.H1;f,a=source(t,x,o);g=x.copy();g[54:,:4]*=10;g,b=source(t,g,o)
    assert a.all() and b.all();np.testing.assert_equal(words(f),words(g))
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.hourly(Path("."),54);t,y,p,q=(dt[k] for k in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);x,ok=source(ht,hx,t-2*tr.H1);a,b=words(x)
    margins=np.c_[a.mean(1),b.mean(1),abs(a).mean(1),abs(b).mean(1)]
    direct=localbook(a);k=direct.sum(1);kind=a[:,-1]+1
    names=("cross","pooled","opposed","local","margins")
    pred={k:q.copy() for k in ("base",*names)};adj=np.zeros(len(t),bool);mo=tr.month(t)
    citations={k:0 for k in names[:-1]};changes=0;fill=0
    for month in np.unique(mo):
        start=int(month.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.H1);te=ok&(mo==month)
        if train.sum()<720 or not te.any(): continue
        take=train|te
        adj|=te
        r,pool,n=ranks(a[train])
        sizes=k[take,None];c=kind[take]
        books=dict(cross=r[c]<sizes,pooled=pool<sizes,opposed=r[2-c]<sizes,local=direct[take])
        assert all(np.array_equal(w.sum(1),k[take]) for w in books.values())
        fill+=int(((n[kind[te]]>0).sum(1)<k[te]).sum())
        changes+=int((books["cross"][te[take]]!=books["pooled"][te[take]]).any(1).sum())
        f=np.zeros((len(t),8));f[:,:4]=margins
        for kn,v in books.items():
            w=fastpack(b[take],v);f[take,4:]=w
            citations[kn]+=int(round(8*w[te[take],0].sum()))
            pred[kn][te]=tr.fit(f,q,y,train,te)
        pred["margins"][te]=tr.fit(margins,q,y,train,te)
    assert adj.any() and all(np.array_equal(v[~adj],q[~adj]) for v in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
      cited_letters=citations,lexicon_differs_vs_pool=changes,fallback_context_windows=fill,
      changed_vs_pooled=int(((pred["cross"]>p)!=(pred["pooled"]>p)).sum()),pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))

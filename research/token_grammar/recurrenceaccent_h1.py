"""H1-789: volume accent on the middle of a minute-scale return triangle."""
from hashlib import sha256
from itertools import combinations
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.volumeplacement_h1_744 import window
from research.token_grammar.wickchoir import read,summary


PROTOCOL="de91b94575fb76efa6df61f2cd3768a277fea54a"
TRI=np.array([(i,j,k) for i,j,k in combinations(range(12),3) if j-i>=2 and k-j>=2]).T
PAIR=np.array([(i,j) for i,j in combinations(range(12),2) if j-i>=2]).T
def div(x,y):
    return np.divide(x,y,out=np.zeros_like(x),where=y>0)
def motifs(c,v,span):
    i,j,k=TRI;a,b=PAIR
    tol=span[:,None]/8
    close=lambda x,y:abs(c[:,x]-c[:,y])<=tol+1e-14
    triangle=close(i,j)&close(j,k)&close(i,k);edge=close(a,b)
    sign=np.sign(c[:,k]-c[:,i]);n=triangle.sum(1)
    def f(v):
        x=v[:,j]-.5*(v[:,i]+v[:,k])
        return np.c_[div((x*triangle).sum(1),n),div((x*sign*triangle).sum(1),n)]
    diff=v[:,b]-v[:,a];en=edge.sum(1)
    return np.c_[edge.mean(1),triangle.mean(1)],f(v),f(np.roll(v,3,1)),np.c_[div((diff*edge).sum(1),en),
                         div((abs(diff)*edge).sum(1),en)],n
def feature(z):
    x=z.reshape(-1,12,5,5)
    o=np.log(x[:,0,0,0]);c=np.log(x[:,:,-1,3]);v=x[:,:,:,4].sum(2)
    span=np.log(x[:,:,:,1].max((1,2))/x[:,:,:,2].min((1,2)))
    rank=np.sign(v[:,:,None]-v[:,None,:]).sum(2)/11
    u,w,r,e,n=motifs(c,rank,span)
    base=np.c_[u,div(c[:,-1]-o,span),div(v[:,-3:].sum(1),v.sum(1))]
    return dict(cross=np.c_[base,w],rotated=np.c_[base,r],pairs=np.c_[base,e],margins=base),n
def check():
    c=np.arange(12, dtype=float)[None].copy();c[0,4]=c[0,8]=c[0,0]
    v=np.zeros_like(c);v[0,4]=1
    _,a,b,_,n=motifs(c,v,np.array([0.]));assert n[0]==1
    np.testing.assert_equal(a,[[1.,0.]]);assert b[0,0]!=1
    assert motifs(np.arange(12,dtype=float)[None],v,np.array([0.]))[-1][0]==0
    t=np.arange(100)*60;x=np.tile([10.,14.,8.,12.,1.],(100,1))
    o=t[[80]];a,g=window(t,x,o);x[81:,:4]*=10;b,gg=window(t,x,o)
    assert g.all() and gg.all()
    for k,v in feature(a)[0].items():np.testing.assert_equal(v,feature(b)[0][k])
def run(out):
    check();folder=Path("input");pins=tr.validate_minute_sources(folder,Path("input-manifest.json"))
    assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.hourly(Path("."),54);t,y,p,q=(dt[k] for k in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    ht,hx=read("M1",folder,60);z,ok=window(ht,hx,t-tr.H1-120)
    chunks=[feature(z[i:i+2000]) for i in range(0,len(z),2000)]
    choices={k:np.concatenate([x[0][k] for x in chunks]) for k in chunks[0][0]}
    triangles=np.concatenate([x[1] for x in chunks]);del z,hx,chunks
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
      minute_manifest_sha256=sha256(Path('input-manifest.json').read_bytes()).hexdigest(),
      triangle_fraction=float(np.mean(triangles[adj]>0)), median_triangles=float(np.median(triangles[adj])),
      changed_vs_cross={k:int(np.sum((v>p)!=(pred['cross']>p))) for k,v in pred.items()},
      repairs_harms={k:[int(np.sum(((w>p)==y)&((q>p)!=y))),int(np.sum(((w>p)!=y)&((q>p)==y)))] for k,w in pred.items()},pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))



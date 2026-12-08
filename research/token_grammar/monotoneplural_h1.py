from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.cancelwall_h1 import source
from math import comb
from itertools import combinations,permutations
from research.token_grammar import monotoneedit_h1 as mono
PROTOCOL="3e432c0e01932df653aaa6f9e5238020bcf447ed"
def multiplicity(s):
    out=[]
    for a in (s,-s):
        v=np.ones_like(a,dtype=int);c=v.copy()
        for k in range(1,a.shape[1]):
            can=a[:,:k]<a[:,k,None]
            best=(v[:,:k]*can).max(1)
            v[:,k]=best+1
            g=(c[:,:k]*can*(v[:,:k]==best[:,None])).sum(1)
            c[:,k]=np.where(best>0,g,1)
        out.extend(((c*(v==v.max(1)[:,None])).sum(1),c[:,-1]))
    return np.column_stack(out)
def upper(lengths):
    u=np.array([0,*[comb(16,n) for n in range(1,17)]])
    f=np.array([0,*[comb(15,n-1) for n in range(1,17)]])
    l=np.rint(lengths*16).astype(int)
    return np.column_stack((u[l[:,0]],f[l[:,1]],u[l[:,2]],f[l[:,3]]))
def encode(a):
    s=np.round(a[:,:,3],12)
    full,l,_,_=mono.encode(a)
    w=np.c_[s[:,:1],np.roll(s[:,1:-1],3,axis=1),s[:,-1:]]
    p=multiplicity(s);q=multiplicity(w);r=upper(l)
    assert (p<=r).all() and (p>0).all()
    return np.c_[full,l],np.log2(p)/16,np.log2(q)/16,np.log2(r)/16
def brute(v):
    out=[]
    for z in (v,-v):
        sets=[i for n in range(1,len(z)+1) for i in combinations(range(len(z)),n)
              if all(z[a]<z[b] for a,b in zip(i,i[1:]))]
        for group in (sets,[i for i in sets if i[-1]==len(z)-1]):
            L=max(map(len,group));out.append(sum(len(i)==L for i in group))
    return out
def fixture():
    x=np.array(list(permutations(range(5))))
    n=multiplicity(x); np.testing.assert_equal(n,np.array([brute(z) for z in x]))
    k=mono.glyph(x);have={}
    for l,a in zip(map(tuple,k),map(tuple,n)):
        if l in have and a!=have[l]: return
        have[l]=a
    raise AssertionError("no synthetic ambiguity")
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
    a,ok=source(ht,hx,end);m,z,w,h=encode(a)
    obs=dict(cross=np.c_[m,z],rotate=np.c_[m,w],bound=np.c_[m,h],margins=m)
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
      multiple_analysis=int((z[adj]>0).any(1).sum()),bound_diff=int((z[adj]!=h[adj]).any(1).sum()),
      decisions_vs_rotate=int(((pred["cross"]>p)!=(pred["rotate"]>p)).sum()),
      decisions_vs_margins=int(((pred["cross"]>p)!=(pred["margins"]>p)).sum()),
      pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))

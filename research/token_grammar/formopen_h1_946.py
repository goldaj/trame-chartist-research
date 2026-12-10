"""H1-946: predictive use of the open FORMCUBE prefix."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit

from itertools import product
from research.trame_parallel.gram_formcube_open import build

PROTOCOL="a395bf4f7b6c685075eeb451ba2b8722f039087e233d402bcd63cfc39968c1d4"

def synth():
    a,b=build()
    r=np.array(list(product(range(3),repeat=7)))
    words=[''.join('ABC'[j] for j in v) for v in r]
    raw=np.array([[a[s],b[s]] for s in words])
    v=np.log1p(raw)
    c=np.column_stack([(r==s).sum(1) for s in range(3)]+[r[:,0],r[:,-1]])
    _,i=np.unique(c,axis=0,return_inverse=True)
    total=np.zeros((i.max()+1,2))
    np.add.at(total,i,v);m=total[i]/np.bincount(i)[i,None]
    z=np.where(np.abs(v-m)<1e-12,0,v-m)
    s1,s2=map(words.index,('AAABBBA','AABBABA'))
    np.testing.assert_array_equal(raw[[s1,s2]],[[0,0],[0,2]])
    np.testing.assert_array_equal(m[s1],m[s2])
    assert z[s1,1]!=z[s2,1]
    check=np.zeros_like(total)
    np.add.at(check,i,z)
    np.testing.assert_allclose(check,0,atol=2e-14)
    content=np.column_stack([np.ones(len(r)),c[:,:3]/7,c[:,3:]-1])
    perm=(r[:,[0,2,4,1,3,5,6]]@(3**np.arange(6,-1,-1))).astype(int)
    return dict(full=np.column_stack([content,z]),content=np.column_stack([content,np.zeros_like(z)]),
                mean=np.column_stack([content,m]),permuted=np.column_stack([content,z[perm]]))

def make(t,x,end):
    n=len(end); table=synth()
    mat={k:np.zeros((n,8)) for k in table}
    ok=np.zeros(n,bool)
    for a in range(0,n,2048):
        s=slice(a,a+2048)
        times=end[s,None]-tr.H1*np.arange(6,-1,-1)
        ix=np.minimum(np.searchsorted(t,times),len(t)-1);z=x[ix]
        ok[s]=(t[ix]==times).all(1)&np.isfinite(z).all((1,2))&(z[:,:,0]>0).all(1)
        ratio=np.divide(z[:,:,3],z[:,:,0],out=np.ones(z.shape[:2]),where=z[:,:,0]>0)
        code=np.where(ratio<.9988,0,np.where(ratio>1.0012,2,1))@(3**np.arange(6,-1,-1))
        for name,value in table.items():mat[name][s]=value[code]
    return mat,ok

def run(out):
    root=Path(".");f=root/"input"
    assert sha256(tr.files(f,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,base=tr.hourly(root,54);t,y,p,q=(dt[n] for n in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    ht,hx=read("H1",f,tr.H1)
    stamp=lambda x:int(np.datetime64(x,"s").astype(int))
    ts=ht[(ht>=stamp("2013-01-01"))]
    old,oo=gather(ht,np.log(hx[:,3]),ts,tr.H1,1);yy=old[:,-1]>old[:,0]
    ii=np.searchsorted(ts,t)
    assert np.array_equal(ts[ii],t) and np.array_equal(yy[ii],y)
    end=ts-3*tr.H1
    mat,complete=make(ht,hx,end)
    ok=oo&complete
    embargo=stamp("2017-01-01")-20*tr.H1
    short=(ts>=stamp("2015-01-01"))&(ts<embargo)&ok
    rich=(ts<embargo)&ok
    adj=ok[ii];pp={"base":q.copy()}
    assert rich.sum()>short.sum()>15000 and adj.any()
    for name,qx in mat.items():
        for label,train in (("short",short),("long",rich)):
            k=name+"_"+label
            closed=qx[:,0]>0;c=closed[ii]&adj
            pp[k]=q.copy()
            if c.any() and (train&closed).sum()>=40:pp[k][c]=np.clip(q[c]+.5*fit(qx,yy,train&closed,ii[c]),0,1)
    pp["cross"]=pp.pop("full_long")
    viable=(mat["mean"][ii,6:]+mat["full"][ii,6:]>1e-12).any(1)&adj
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=base,n_short=int(short.sum()),n_long=int(rich.sum()),
      coverage=int(adj.sum()),prefix_hours=7,viable_prefixes=int(viable.sum()),
      pooled=summary(t,y,p,pp))
    correct=(pp["cross"]>p)==y; refok=(q>p)==y
    result["decision_changes"]={"repairs":int((correct&~refok).sum()),"degradations":int((~correct&refok).sum())}
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pp)
if __name__=="__main__":
    run(Path(sys.argv[1]))

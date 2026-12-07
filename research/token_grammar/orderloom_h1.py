"""Centered joint rank frequencies in two pair-distance bands."""
from hashlib import sha256
import itertools
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read, summary

PROTOCOL="ff4c60aea1d0ccf65b6ade9778297faf0b6f6edc"

def glyph(r,v):
    i,j=np.triu_indices(r.shape[1],1)
    a=np.sign(r[:,j]-r[:,i]); b=np.sign(v[:,j]-v[:,i])
    marg=[]; joint=[]; ties=[]
    for keep in (j-i==1,j-i>1):
        p=a[:,keep]; q=b[:,keep]
        marg.extend((p.mean(1),q.mean(1)))
        ties.extend(((p==0).mean(1),(q==0).mean(1)))
        for x,y in itertools.product((-1,1),repeat=2):
            u=p==x; w=q==y
            joint.append((u&w).mean(1)-u.mean(1)*w.mean(1))
    return np.column_stack(marg),np.column_stack(joint),np.column_stack(ties)

def gather(t,x,origin):
    wanted=origin[:,None]-np.arange(11,-1,-1)*tr.H1
    j=np.minimum(np.searchsorted(t,wanted),len(t)-1)
    b=x[j]
    return np.round(np.log(b[:,:,3]/b[:,:,0]),12),b[:,:,4],(t[j]==wanted).all(1)

def check():
    seen={}
    r=np.array([[0,3,1,2]])
    for p in itertools.permutations(range(4)):
        v=np.asarray([p])
        m,j,_=glyph(r,v)
        k=tuple(m[0])
        if k in seen and not np.allclose(j,seen[k]):
            break
        seen[k]=j
    else: raise AssertionError("ordinal collision not separated")
    for a,b in zip(glyph(r,v),glyph(r*70,v*3)):
        np.testing.assert_array_equal(a,b)
    ht=np.arange(20)*tr.H1
    x=np.repeat([[3.,5.,1.,4.,2.]],20,axis=0)
    a=gather(ht,x,ht[[12]])
    x[13:]*=30
    b=gather(ht,x,ht[[12]])
    for u,v in zip(a,b): np.testing.assert_array_equal(u,v)

def main(out):
    check()
    folder=Path("input")
    assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.hourly(Path("."),54)
    t,y,p,q=(dt[x] for x in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1)
    o=t-tr.H1
    r,v,ok=gather(ht,hx,o)
    _,old,lk=gather(ht,hx,o-7*tr.DAY)
    ok&=lk
    m,j,tie=glyph(r,v)
    _,z,oldtie=glyph(r,old)
    modes=dict(marginal=m,cross=np.c_[m,j],stale=np.c_[m,z])
    pred={key:q.copy() for key in ("base",*modes)}
    adj=np.zeros(len(t),bool)
    mo=tr.month(t)
    for d in np.unique(mo):
        start=int(d.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.H1); ev=ok&(mo==d)
        if train.sum()<720 or not ev.any(): continue
        adj|=ev
        for key,z in modes.items():
            pred[key][ev]=tr.fit(z,q,y,train,ev)
    assert adj.any() and all(np.array_equal(z[~adj],q[~adj]) for z in pred.values())
    correct=(q>p)==y
    repair={key:[int((~correct&((v>p)==y)).sum()),int((correct&((v>p)!=y)).sum())] for key,v in pred.items()}
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
                h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
                tie_means=tie[adj].mean(0).tolist(),stale_tie_means=oldtie[adj].mean(0).tolist(),repairs_damages=repair,
                pooled=summary(t,y,p,pred),matched=summary(t[adj],y[adj],p[adj],{key:v[adj] for key,v in pred.items()}))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    main(Path(sys.argv[1]))

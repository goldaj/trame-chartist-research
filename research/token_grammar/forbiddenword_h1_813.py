"""H1-813: minimal absent binary words, with neutral price changes as breaks."""
from hashlib import sha256
from pathlib import Path
import json,sys
import numpy as np
from research.token_grammar import goldnumeraire_803_719 as ref
from research.token_grammar import triscope as tr
from research.token_grammar.tandemlock_h1_805 import fit
from research.token_grammar.wickchoir import read,summary
PROTOCOL="98ba668bb1071b04edc16612b8212f5aaf04438c"
SEED=20261209
def mask(s):
    u=(s>0).astype(int);valid=s!=0
    pair=2*u[:,:-1]+u[:,1:];triple=4*u[:,:-2]+2*u[:,1:-1]+u[:,2:]
    p=valid[:,:-1]&valid[:,1:];w=p[:,:-1]&p[:,1:]
    big=np.column_stack([((pair==i)&p).any(1) for i in range(4)])
    has=np.column_stack([((triple==i)&w).any(1) for i in range(8)])
    k=np.arange(8);missing=(~has)&big[:,k//2]&big[:,k%4]
    assert not (missing&has).any()
    return missing,has
def check():
    a=np.array([[1,1,1,-1,-1,-1],[1,1,-1,1,-1,-1]])
    x,h=mask(a);assert a.sum(1).tolist()==[0,0] and x.sum(1).tolist()==[0,4]
    s=np.array([[-1,-1,0,-1]])
    assert not mask(s)[1].any()
def bench(t,y,p,q,z,ok):
    s=np.sign(np.round(np.diff(z,axis=1),12))
    m=np.c_[s[:,-1],(s>0).mean(1),(s<0).mean(1),(s[:,:-1]*s[:,1:]<0).mean(1)]
    a,b=mask(s);permutation=np.r_[np.random.default_rng(SEED).permutation(15),15]
    fake,_=mask(s[:,permutation])
    pred,adj=fit(t,y,p,q,dict(cross=np.c_[m,a],present=np.c_[m,b],shuffled=np.c_[m,fake],margins=m),ok)
    assert adj.any()
    record=dict(n=int(adj.sum()),missing_at_least_one=int(a[adj].any(1).sum()),mean_missing=float(a[adj].sum(1).mean()),
       mask_moved=int((a[adj]!=fake[adj]).any(1).sum()),
       repairs={k:[int(np.sum(((v>p)==y)&((q>p)!=y))),int(np.sum(((v>p)!=y)&((q>p)==y)))] for k,v in pred.items()},
       matched=summary(t[adj],y[adj],p[adj],{k:v[adj] for k,v in pred.items()}),pooled=summary(t,y,p,pred))
    return record,adj,pred
def run(out):
    check();root=Path(".")
    dt,base=tr.hourly(root,54);t,y,p,q=(dt[n] for n in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    f=root/"input"
    assert sha256(tr.files(f,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    ht,hx=read("H1",f,tr.H1);grid=t[:,None]-3*tr.H1-np.arange(16,-1,-1)*tr.H1
    v,ok,_=ref.on_grid(grid,ht,hx[:,3],0)
    args=(t,y,p,q)
    info,adj,pred=bench(*args,v,ok.all(1))
    bt,bp,gt,gp,src=ref.build(root)
    b,bok,_=ref.on_grid(grid,bt,bp,0);g,gok,_=ref.on_grid(grid,gt,gp,6*tr.H1)
    _old,lok,_=ref.on_grid(grid-7*tr.DAY,gt,gp,6*tr.H1)
    same=(bok&gok&lok).all(1)
    usd,ma,up=bench(*args,b,same);gold,ga,gp=bench(*args,b-g,same)
    np.testing.assert_array_equal(ma,ga)
    comparative=summary(t[ga],y[ga],p[ga],{k:v[ga] for k,v in dict(base=q,cross=gp["cross"],usd=up["cross"],gold_present=gp["present"],usd_present=up["present"]).items()})
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),seed=SEED,
      h1_sha256=tr.SOURCE,reference_sha256=base,native=info,usd=usd,gold=gold,comparative=comparative,**src)
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,gold_adjustable=ga,**pred,
       **{"gold_"+k:v for k,v in gp.items()},**{"usd_"+k:v for k,v in up.items()})
if __name__=="__main__":
    run(Path(sys.argv[1]))

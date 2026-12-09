"""H1-810: confirmations and tensions limited by their weaker clause."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import goldnumeraire_803_719 as ref
from research.token_grammar import triscope as tr
from research.token_grammar.tandemlock_h1_805 import fit
from research.token_grammar.wickchoir import read,summary
PROTOCOL="b76917374225c577b988867c16a4b2cb251d4f8b"
I,J=np.triu_indices(4,1)
def pack(x,z,product=False):
    a=x[:,I];b=z[:,J]
    same=a*b>0;opp=a*b<0
    strength=abs(a*b) if product else np.minimum(abs(a),abs(b))
    return np.c_[x,np.sign(a)*same*strength,opp*strength]
def check():
    a=np.array([[.25,1,1,0],[.5,.5,-1,0]])
    a1=pack(a,a);a2=pack(a,a,True)
    np.testing.assert_equal(a2[:,4],[.25,.25])
    np.testing.assert_equal(a1[:,4],[.25,.5])
    assert np.any(a1[1,10:]>0)
def score(t,y,p,q,new,old,ok):
    x=ref.desc(new)[:,1::2]; z=ref.desc(old)[:,1::2]
    obs=dict(cross=pack(x,x),product=pack(x,x,True),margins=x,lagged=pack(x,z))
    pred,adj=fit(t,y,p,q,obs,ok)
    assert adj.any()
    rr={k:[int(np.sum(((v>p)==y)&((q>p)!=y))),int(np.sum(((v>p)!=y)&((q>p)==y)))] for k,v in pred.items()}
    descp=dict(n=int(adj.sum()),repairs=rr,
       tension=float((obs["cross"][adj,10:]>0).any(1).mean()),
       difference_from_product=float((abs(obs["cross"][adj]-obs["product"][adj])>1e-12).any(1).mean()),
       matched=summary(t[adj],y[adj],p[adj],{k:v[adj] for k,v in pred.items()}),pooled=summary(t,y,p,pred))
    return descp,adj,pred
def run(out):
    check();root=Path(".")
    dt,base=tr.hourly(root,54);t,y,p,q=(dt[n] for n in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    f=root/"input"
    assert sha256(tr.files(f,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    ht,hx=read("H1",f,tr.H1);grid=t[:,None]-3*tr.H1-np.arange(16,-1,-1)*tr.H1
    v,ok,_=ref.on_grid(grid,ht,hx[:,3],0);past,old,_=ref.on_grid(grid-24*tr.H1,ht,hx[:,3],0)
    args=(t,y,p,q)
    info,adj,pred=score(*args,v,past,(ok&old).all(1))
    bt,bp,gt,gp,src=ref.build(root)
    b,bok,_=ref.on_grid(grid,bt,bp,0);g,gok,_=ref.on_grid(grid,gt,gp,6*tr.H1)
    bo,bi,_=ref.on_grid(grid-24*tr.H1,bt,bp,0);go,gi,_=ref.on_grid(grid-24*tr.H1,gt,gp,6*tr.H1)
    same=(bok&gok&bi&gi).all(1)
    usd,ma,up=score(*args,b,bo,same);gold,ga,gp=score(*args,b-g,bo-go,same)
    np.testing.assert_array_equal(ma,ga)
    comparative=summary(t[ga],y[ga],p[ga],{k:v[ga] for k,v in dict(base=q,cross=gp["cross"],usd=up["cross"],gold_product=gp["product"],usd_product=up["product"]).items()})
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=base,native=info,usd=usd,gold=gold,comparative=comparative,**src)
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,gold_adjustable=ga,**pred,
       **{"gold_"+k:v for k,v in gp.items()},**{"usd_"+k:v for k,v in up.items()})
if __name__=="__main__":
    run(Path(sys.argv[1]))

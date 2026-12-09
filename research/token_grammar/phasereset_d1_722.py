"""D1-722: grammar distance to two alternating phases with a causal window."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import goldnumeraire_803_719 as ref
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
PROTOCOL="c322e9545e91e201d423f2c568572e9f40f76c6f"
SEED=20261209
def pack(s,mode):
    n,w=s.shape;pos=np.arange(w)
    r=s*(1-2*(pos%2))
    pre=np.c_[np.zeros(n),r.cumsum(1)]
    total=pre[:,-1];abs0=abs(total);count=(s!=0).sum(1)
    if mode=="single":
        span=np.zeros(n);cost=abs0
    else:
        ii=np.array([12] if mode=="fixed" else list(range(6,19)))
        vv=abs(pre[:,ii])+abs(total[:,None]-pre[:,ii])
        who=vv.argmax(1);cost=vv[np.arange(n),who];span=np.where(cost>abs0,ii[who],0)
    return np.c_[(count-cost)/(2*w),(cost-abs0)/(2*w),span/w,s.mean(1)]
def check():
    a=1-2*(np.arange(24)%2)
    b=a.copy();b[12:]*=-1
    assert a.sum()==b.sum()
    p=pack(np.array([a,b]),"split")
    assert p[0].tolist()==[0.,0.,0.,0.] and p[1].tolist()==[0.,.5,.5,0.]
    assert pack(b[None],"single")[0,0]==.5
    a=np.arange(26,dtype=float); t=np.arange(26)*tr.H1;g=t[:25];y=a.copy()+100
    v=ref.on_grid(g,t,y,0)[0];y[-1]*=17
    np.testing.assert_array_equal(v,ref.on_grid(g,t,y,0)[0])
def fit(t,y,p,q,obs,ok):
    pred={k:q.copy() for k in ("base",*obs)};adj=np.zeros(len(t),bool);mo=tr.month(t)
    for m in np.unique(mo):
        start=int(m.astype("datetime64[s]").astype(int))
        match=ok&(mo==m);train=ok&(t<start-20*tr.DAY)
        if train.sum()<90 or not match.any():continue
        adj|=match
        for kn,v in obs.items():pred[kn][match]=tr.fit(v,q,y,train,match)
    return pred,adj
def run(out):
    check();root=Path(".")
    dt,baseline=tr.daily_record(root,38);t,y,p,q=(dt[n] for n in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    f=root/"input"
    assert sha256(tr.files(f,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    ht,hx=read("H1",f,tr.H1);grid=t[:,None]-2*tr.DAY-np.arange(24,-1,-1)*tr.H1
    v,ok,_=ref.on_grid(grid,ht,hx[:,3],0)
    signs=lambda a:np.sign(np.round(np.diff(a,axis=1),12))
    s=signs(v)
    perm=np.r_[np.random.default_rng(SEED).permutation(23),23]
    x=pack(s,"split");z=pack(s,"fixed");single=pack(s,"single");shuf=pack(s[:,perm],"split")
    pp,adj=fit(t,y,p,q,dict(cross=x,fixed=z,single=single,shuffled=shuf),ok.all(1))
    bt,bp,gt,gp,src=ref.build(root)
    b,bok,_=ref.on_grid(grid,bt,bp,0);g,gok,age=ref.on_grid(grid,gt,gp,6*tr.H1)
    usd=pack(signs(b),"split");gold=pack(signs(b-g),"split")
    gp_,ga=fit(t,y,p,q,dict(cross=gold,usd=usd), (bok&gok).all(1))
    assert adj.any() and ga.any()
    repairs=lambda preds:{k:[int(np.sum(((v>p)==y)&((q>p)!=y))),int(np.sum(((v>p)!=y)&((q>p)==y)))] for k,v in preds.items()}
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),seed=SEED,
      h1_sha256=tr.SOURCE,reference_sha256=baseline,
      adjustable=int(adj.sum()),covered=int(ok.all(1).sum()),found=int((x[adj,2]>0).sum()),
      mean_reduction={k:float(v[adj,1].mean()) for k,v in (("primary",x),("fixed",z),("shuffled",shuf))},
      repairs=repairs(pp),gold_repairs=repairs(gp_),
      pooled=summary(t,y,p,pp),gold=summary(t[ga],y[ga],p[ga],{k:v[ga] for k,v in gp_.items()}),
      gold_changed_cut=int((gold[ga,2]!=usd[ga,2]).sum()),gold_max_end_age_hours=float(age[ga,-1].max()/tr.H1),**src)
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,gold_adjustable=ga,**pp,**{"gold_"+k:v for k,v in gp_.items()})
if __name__=="__main__":
    run(Path(sys.argv[1]))

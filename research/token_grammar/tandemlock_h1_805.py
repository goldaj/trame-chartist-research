"""H1-805: typed tandem suffixes as causal boundary markers."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import goldnumeraire_803_719 as ref
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
PROTOCOL="64cfc8b312a5ed38a696f9e9e1eed72c2bfcfd3c"
def pack(s,mode):
    n,w=s.shape
    when=np.zeros(n,int); span=np.zeros(n,int);mean=np.zeros(n)
    if mode=="fixed":
        when[:]=w//2; span[:]=2;mean[:]=s[:,w//2-2:w//2].mean(1)
    else:
        for i in range(4,w+1):
            for k in (2,3):
                if i<2*k:continue
                a,b=s[:,i-2*k:i-k],s[:,i-k:i]
                bb=np.roll(b,1,axis=1) if mode=="rotated" else b
                ok=(a==bb).all(1)&(a!=0).all(1)
                when[ok]=i;span[ok]=k;mean[ok]=b[ok].mean(1)
    tailmask=np.arange(w)[None,:]>=when[:,None]
    tail=(s*tailmask).sum(1)/np.maximum(1,tailmask.sum(1))
    return np.c_[when/w,span/3,mean,tail],when
def fit(t,y,p,q,obs,ok):
    pred={k:q.copy() for k in ("base",*obs)};adj=np.zeros(len(t),bool);mo=tr.month(t)
    for m in np.unique(mo):
        start=int(m.astype("datetime64[s]").astype(int))
        match=ok&(mo==m);train=ok&(t<start-20*tr.H1)
        if train.sum()<720 or not match.any():continue
        adj|=match
        for kn,v in obs.items():pred[kn][match]=tr.fit(v,q,y,train,match)
    return pred,adj
def check():
    a=np.array([[1,-1,1,-1],[1,1,-1,-1]])
    x,l=pack(a,"tandem")
    assert a.sum(1).tolist()==[0,0] and l.tolist()==[4,0]
    t=np.arange(20)*tr.H1;b=np.arange(20)+100.;g=t[:17]
    s=ref.on_grid(g,t,b,0)[0];b[-1]*=17
    np.testing.assert_array_equal(s,ref.on_grid(g,t,b,0)[0])
    x=pack(np.sign(np.diff(s))[None,:],"tandem")[0]
    np.testing.assert_array_equal(x,pack(np.sign(np.diff(ref.on_grid(g,t,b,0)[0]))[None,:],"tandem")[0])
def run(out):
    check();root=Path(".")
    dt,baseline=tr.hourly(root,54);t,y,p,q=(dt[n] for n in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    f=root/"input"
    assert sha256(tr.files(f,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    ht,hx=read("H1",f,tr.H1);grid=t[:,None]-3*tr.H1-np.arange(16,-1,-1)*tr.H1
    v,ok,_=ref.on_grid(grid,ht,hx[:,3],0)
    signs=lambda a:np.sign(np.round(np.diff(a,axis=1),12))
    s=signs(v)
    x,xc=pack(s,"tandem");z,zc=pack(s,"rotated");fixed,_=pack(s,"fixed")
    pp,adj=fit(t,y,p,q,dict(cross=x,rotated=z,fixed=fixed),ok.all(1))
    bt,bp,gt,gp,src=ref.build(root)
    b,bok,_=ref.on_grid(grid,bt,bp,0);g,gok,age=ref.on_grid(grid,gt,gp,6*tr.H1)
    _old,lok,_=ref.on_grid(grid-7*tr.DAY,gt,gp,6*tr.H1)
    usd,uc=pack(signs(b),"tandem");gold,gc=pack(signs(b-g),"tandem")
    gp_,ga=fit(t,y,p,q,dict(cross=gold,usd=usd), (bok&gok&lok).all(1))
    assert adj.any() and ga.sum()==10041, (int(adj.sum()),int(ga.sum()))
    repairs=lambda preds:{k:[int(np.sum(((v>p)==y)&((q>p)!=y))),int(np.sum(((v>p)!=y)&((q>p)==y)))] for k,v in preds.items()}
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=baseline,
      adjustable=int(adj.sum()),covered=int(ok.all(1).sum()),found=int((xc[adj]>0).sum()),found_rotated=int((zc[adj]>0).sum()),changed_cut=int((xc[adj]!=zc[adj]).sum()),
      mean_age=float(np.mean(16-xc[adj])),repairs=repairs(pp),gold_repairs=repairs(gp_),
      pooled=summary(t,y,p,pp),gold=summary(t[ga],y[ga],p[ga],{k:v[ga] for k,v in gp_.items()}),
      gold_changed_cut=int((gc[ga]!=uc[ga]).sum()),gold_max_end_age_hours=float(age[ga,-1].max()/tr.H1),**src)
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,gold_adjustable=ga,**pp,**{"gold_"+k:v for k,v in gp_.items()})
if __name__=="__main__":
    run(Path(sys.argv[1]))

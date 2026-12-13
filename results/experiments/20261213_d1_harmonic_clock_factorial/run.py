from pathlib import Path
from hashlib import sha256
import json
import sys
import numpy as np
from research.token_grammar import harmonic_d1_887 as h

def run(existing):
    h.check()
    tr=h.tr;root=Path(".");f=root/"input"
    assert sha256(Path(h.__file__).read_bytes()).hexdigest()=="8c8aa860aa8380b17d7376ee8264e1917911a6377ddf6a7fab9bf9b5854b65ee"
    assert sha256(tr.files(f,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,_=tr.daily_record(root,38);t,y,p,q=(dt[n] for n in ("t","y","prior","additive"))
    assert len(t)==1826 and (t%tr.DAY==0).all() and t.max()<tr.END
    ht,hx=h.read("H1",f,tr.H1)
    stamp=lambda x:int(np.datetime64(x,"s").astype(int))
    ts=ht[(ht>=stamp("2013-01-01"))&(ht%tr.DAY==0)]
    old,oo=h.gather(ht,np.log(hx[:,3]),ts,tr.DAY,1); yy=old[:,-1]>old[:,0]
    ii=np.searchsorted(ts,t)
    assert np.array_equal(ts[ii],t) and np.array_equal(yy[ii],y)
    mat,complete,_=h.make(ht,hx,ts-2*tr.DAY);ok=oo&complete
    emb=stamp("2017-01-01")-20*tr.DAY;train=(ts<emb)&ok
    mon=ok[ii]; y=y.astype(bool);preds={"TWIN":q.copy()}
    X=dict(P=mat["front"],A=mat["eventclock"])
    diff=np.any(X["P"]!=X["A"],axis=1)&ok
    for a,z in X.items():
        w=z[train]; mu=w.mean(0);sd=np.maximum(1.,w.std(0));u=(w-mu)/sd
        beta=np.linalg.solve(u.T@u/len(u)+.1*np.eye(u.shape[1]),u.T@(yy[train]-yy[train].mean())/len(u))
        for b,g in X.items():
            v=q.copy();v[mon]=np.clip(q[mon]+.5*((g[ii[mon]]-mu)/sd)@beta,0,1)
            preds[a+b]=v
    with np.load(existing,allow_pickle=False) as z:
        for k,v in (("t",t),("y",y),("prior",p),("base",q)):
            np.testing.assert_array_equal(z[k],v)
        np.testing.assert_allclose(z["cross"],preds["PP"],atol=1e-14,rtol=0)
        np.testing.assert_allclose(z["eventclock_long"],preds["AA"],atol=1e-14,rtol=0)
    for a,b in (("PP","PA"),("AP","AA")):
        np.testing.assert_array_equal(preds[a][~diff[ii]],preds[b][~diff[ii]])
    def effect(ka,kb):
        a,b=preds[ka]>p,preds[kb]>p
        return dict(n=int((a!=b).sum()),n_identical_fields=int(((a!=b)&~diff[ii]).sum()),
                    repairs=int(((a==y)&(b!=y)).sum()),harms=int(((a!=y)&(b==y)).sum()))
    # Monthly, paired, 2000 fixed resamples; all changes use the same reference.
    _,g=np.unique(t.astype("datetime64[s]").astype("datetime64[M]"),return_inverse=True)
    bs=np.random.default_rng(20261213).integers(g.max()+1,size=(2000,g.max()+1))
    den=np.array([np.bincount(g,weights=y==c)[bs].sum(1) for c in (0,1)])
    def contrast(ka,kb):
        da=((preds[ka]>p)==y).astype(int)-((preds[kb]>p)==y).astype(int)
        sums=np.array([np.bincount(g,weights=da*(y==c))[bs].sum(1) for c in (0,1)])
        return dict(**effect(ka,kb),ci_pp=np.quantile(100*(sums/den).mean(0),[.025,.975]).tolist())
    out=dict(training=int(train.sum()),diff_train=int((diff&train).sum()),diff_MON=int(diff[ii].sum()))
    out["scores"]={k:dict(ba=float(50*(((v>p)[y]).mean()+(~(v>p)[~y]).mean())),
                           brier=float(np.mean((v-y)**2)),**effect(k,"TWIN")) for k,v in preds.items()}
    out["contrasts"]={a+"-"+b:contrast(a,b) for a,b in [("PA","PP"),("AA","AP"),("AP","PP"),("AA","PA"),("AA","PP")]}
    print(json.dumps(out,indent=2))
if __name__=="__main__":run(sys.argv[1])

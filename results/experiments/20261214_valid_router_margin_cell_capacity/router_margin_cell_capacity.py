from collections import deque
from pathlib import Path
import hashlib,json,numpy as np,sys

R={
 "H":("exotic",54,"cut",3600,64, "ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546",
      ((765,"prior_relay"),(720,"priors_frozen"))),
 "D":("daily",39,"additive",86400,32,"2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383",
      ((681,"prior_relay"),(635,"priors_frozen")))}
REG="872f6e8dc634bf26e3ef6e6a770524109b8059d4f73fedc3c414a9cb666a441e"
MON=int(np.datetime64("2019-01-01","s").astype(int))
END=int(np.datetime64("2022-01-01","s").astype(int))
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()

def run(root,h,M):
    prefix,num,key,step,window,ref,menu=R[h]
    f=root/f"{prefix}{num}"/"private_predictions.npz"
    assert sha(f)==ref
    with np.load(f,allow_pickle=False) as Z:
        t=Z["t"].astype("int64")
        assert t.max()<END and np.all(np.diff(t)>0)
        y=Z["y"].astype(bool); p=Z["prior"]; B=Z[key]
    b=B>p; votes=[]
    for i,k in menu:
        f=root/f"{prefix}{i}"/"a/private_predictions.npz"
        assert sha(f)==M[i]
        with np.load(f,allow_pickle=False) as Z:
            assert np.array_equal(Z["t"],t)
            assert np.array_equal(Z["y"],y) and np.array_equal(Z["base"],B)
            q=Z["cross"];a=Z["adjustable"];threshold=Z[k]
        assert a.dtype==np.bool_ and q.shape==threshold.shape==b.shape and np.isfinite(q).all() and np.isfinite(threshold).all()
        votes.append(np.where(a,q>threshold,b))
    V=np.stack(votes)
    o=t-step
    keep=o>=MON
    warm=t<o[keep].min()
    assert np.all(t[warm]<o[keep].min()) and not np.any(warm&keep)
    Y=y[keep]; Q=b[keep]; good=Q==Y
    ww=.5/np.bincount(Y.astype(int),minlength=2)[Y.astype(int)]
    tw=.5/np.bincount(y[warm].astype(int),minlength=2)[y.astype(int)]
    avail=(V!=b)
    motif=avail[0].astype(int)+2*avail[1].astype(int)
    q=np.abs(B-p)
    cuts=[np.quantile(q[warm&(b==k)],[.25,.5,.75]) for k in (False,True)]
    bands=np.empty(len(q),dtype=int)
    for k in (False,True):
        bands[b==k]=np.searchsorted(cuts[int(k)],q[b==k],side="right")
    base=float(ww@good)
    out={"n":len(Y),"train_n":int(warm.sum()),"reference":base,
         "full_oracle":base+float(ww@((motif[keep]>0)&~good)),"cases":{}}
    g=np.unique(o[keep].astype("datetime64[s]").astype("datetime64[M]"),return_inverse=True)[1]
    den=np.stack([np.bincount(g,weights=(Y==s)) for s in (False,True)])
    boot=np.random.default_rng(20261214).integers(den.shape[1],size=(2048,den.shape[1]))
    for tag,ms in (("motif",motif),("sign",motif*2+b),("margin",motif*8+b*4+bands)):
        folds=np.zeros(len(Y),dtype=bool)
        best=np.zeros(len(Y),dtype=bool)
        rows=[]
        for c in np.unique(ms[motif>0]):
            cell=(ms==c)&(motif>0)
            a=cell&warm
            m=cell[keep]
            gh=float(tw@(a*((b!=y).astype(int)-(b==y).astype(int))))
            bad=int((m&~good).sum()); harm=int((m&good).sum())
            delta=float(ww@(m*((~good).astype(int)-good.astype(int))))
            use=a.sum()>=16 and gh>1e-14
            if use:folds|=m
            if delta>1e-14:best|=m
            rows.append(dict(group=int(c),train=int(a.sum()),monitor=int(m.sum()),repairs=bad,harms=harm,
                       train_delta=gh,monitor_delta=delta,selected_train=bool(use)))
        dp=folds*((~good).astype(int)-good.astype(int))
        ds=best*((~good).astype(int)-good.astype(int))
        sums=np.stack([np.bincount(g,weights=dp*(Y==s)) for s in (False,True)])
        out["cases"][tag]=dict(ceiling=base+float(ww@ds),ceil_flips=int(best.sum()),
             transfer=base+float(ww@dp),transfer_flips=int(folds.sum()),
             repairs=int((dp>0).sum()),harms=int((dp<0).sum()),cells=rows,
             ci=np.quantile(.5*(sums[:,boot].sum(axis=-1)/den[:,boot].sum(axis=-1)).sum(axis=0),[.025,.975]).tolist())
    assert abs(out['cases']['motif']['ceiling']-base)<1e-12
    return out

if __name__=="__main__":
    root,reg=map(Path,sys.argv[1:])
    assert sha(reg)==REG
    data=json.loads(reg.read_bytes())
    print(json.dumps({h:run(root,h,{x["id"]:x["sha256"] for x in data[h]["candidates"]}) for h in R},indent=2,allow_nan=False))

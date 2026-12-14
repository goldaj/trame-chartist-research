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

def route(t,h,b,V,y,window,conditioned=True,freeze=None,min_n=16):
    assert np.all(t[1:]>t[:-1])
    o=t-h
    history=[[deque(maxlen=window),deque(maxlen=window)] for _ in V]
    idx=np.zeros(len(t),dtype=np.int8)
    ptr=0
    for j,u in enumerate(o):
        limit=u if freeze is None else min(u,freeze)
        while ptr<j and t[ptr]<limit:
            k=int(b[ptr]) if conditioned else 0
            for i,v in enumerate(V):
                if v[ptr]!=b[ptr]:
                    history[i][k].append(int(v[ptr]==y[ptr]))
            ptr+=1
        k=int(b[j]) if conditioned else 0
        score=0.
        for i,v in enumerate(V):
            if v[j]==b[j]:continue
            mem=history[i][k]
            n=len(mem)
            if n<min_n:continue
            hits=sum(mem)
            if 100*hits>=55*n and hits/n>score:
                score=hits/n
                idx[j]=i+1
    return idx

def fixture():
    rng=np.random.default_rng(20261214)
    b=rng.random(200)>.5
    V=rng.random((2,200))>.5
    y=rng.random(200)>.5
    t=np.arange(200,dtype=int)*10
    v=route(t,10,b,V,y,20,min_n=4)
    for k in (0,50,100,150):
        corrupt=np.where(t>=t[k]-10,~y,y)
        assert np.array_equal(v[:k+1],route(t,10,b,V,corrupt,20,min_n=4)[:k+1])
    assert (route(t,10,b,V,y,20,freeze=t[0],min_n=4)==0).all()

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
    o=t-step; keep=o>=MON; Y=y[keep]; Q=b[keep]; baseline=Q==Y
    ww=.5/np.bincount(Y.astype(int),minlength=2)[Y.astype(int)]
    out={"n":int(keep.sum()),"reference":float(ww@baseline),
         "oracle":float(ww@((V[:,keep]==Y).any(axis=0)|baseline))}
    g=np.unique(o[keep].astype("datetime64[s]").astype("datetime64[M]"),return_inverse=True)[1]
    den=np.stack([np.bincount(g,weights=(Y==s)) for s in (False,True)])
    boot=np.random.default_rng(20261214).integers(den.shape[1],size=(2048,den.shape[1]))
    def assess(v):
        d=(v==Y).astype(int)-baseline.astype(int)
        sums=np.stack([np.bincount(g,weights=d*(Y==s)) for s in (False,True)])
        return dict(ba=float(ww@(v==Y)),repairs=int((d>0).sum()),harms=int((d<0).sum()),
            changes=int((d!=0).sum()),ci=np.quantile(.5*(sums[:,boot].sum(axis=-1)/den[:,boot].sum(axis=-1)).sum(axis=0),[.025,.975]).tolist())
    out["fixed"]={str(i):assess(v[keep]) for (i,_),v in zip(menu,V)}
    out["majority"]=assess((np.column_stack([b,*V]).sum(axis=1)>=2)[keep])
    decks=np.column_stack([b,*V])
    for name,c,f in (("conditional",True,None),("unconditional",False,None),("frozen",True,MON)):
        r=route(t,step,b,V,y,window,c,f)
        assert np.all((r!=0)==(decks[np.arange(len(t)),r]!=b))
        out[name]=assess(decks[np.arange(len(t)),r][keep])
        out[name].update(use_counts=np.bincount(r[keep],minlength=3).tolist(),
                         consecutive_style_changes=int((np.diff(r[keep])!=0).sum()))
    return out

if __name__=="__main__":
    fixture()
    root,reg=map(Path,sys.argv[1:])
    assert sha(reg)==REG
    data=json.loads(reg.read_bytes())
    print(json.dumps({h:run(root,h,{x["id"]:x["sha256"] for x in data[h]["candidates"]}) for h in R},indent=2,allow_nan=False))
